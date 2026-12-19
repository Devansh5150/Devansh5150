"""Builds assets/stats.svg (htop style) from live GitHub data.
Usage: GH_TOKEN=... python scripts/gen_stats.py <username>      (add --placeholder for an empty panel)"""
import datetime, html, json, math, os, sys, urllib.request
from theme import *

e = lambda s: html.escape(str(s), quote=False)

def api(path, data=None):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "Bearer " + os.environ.get("GH_TOKEN", ""), "Accept": "application/vnd.github+json",
        "User-Agent": "profile-stats"}, data=json.dumps(data).encode() if data else None)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def collect(user):
    u = api(f"/users/{user}")
    repos = [r for r in api(f"/users/{user}/repos?per_page=100&type=owner") if not r["fork"]]
    langs = {}
    for r in repos[:40]:
        try:
            for k, v in api(f"/repos/{user}/{r['name']}/languages").items():
                langs[k] = langs.get(k, 0) + v
        except Exception:
            pass
    q = """query($l:String!){user(login:$l){contributionsCollection{totalCommitContributions
      contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}"""
    cc = api("/graphql", {"query": q, "variables": {"l": user}})["data"]["user"]["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    today = datetime.date.today().isoformat()
    days = [d for d in days if d["date"] <= today]
    cur = best = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    cur = run
    if cur == 0 and len(days) > 1:  # today may not have commits yet
        cur = 0
        for d in reversed(days[:-1]):
            if d["contributionCount"]: cur += 1
            else: break
    return dict(repos=u["public_repos"], followers=u["followers"], stars=sum(r["stargazers_count"] for r in repos),
                commits=cc["totalCommitContributions"], contribs=cc["contributionCalendar"]["totalContributions"],
                streak=cur, best=best, langs=langs)

def nice_max(v):
    if v <= 10: return 10
    p = 10 ** int(math.log10(v))
    for m in (1, 2, 5, 10):
        if v <= m * p: return m * p

def render(d, user, placeholder=False):
    W = 860
    cols = [MINT, CY, MG, AMB, "#9aedfe", "#ff5c57"]
    rows = [("repos", d["repos"]), ("stars", d["stars"]), ("followers", d["followers"]),
            ("commits/yr", d["commits"]), ("contribs/yr", d["contribs"])]
    langs = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:6]
    tot = sum(v for _, v in d["langs"].items()) or 1
    body, css, bw = [], [".g{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:gr 1.1s cubic-bezier(.2,.8,.2,1) forwards}"
                         "@keyframes gr{to{transform:scaleX(1)}}"], 230
    for i, (k, v) in enumerate(rows):
        y = 104 + i * 28
        frac = 0 if placeholder else min(v / nice_max(v), 1) if v else 0
        c = cols[i % len(cols)]
        val = "--" if placeholder else v
        body.append(f'<text x="28" y="{y}" fill="{DIM}">{k.ljust(12)}</text>'
                    f'<rect x="150" y="{y - 12}" width="{bw}" height="14" rx="3" fill="{EDGE}"/>'
                    f'<rect class="g" style="animation-delay:{i * .1:.1f}s" x="150" y="{y - 12}" width="{max(frac * bw, 0):.0f}" height="14" rx="3" fill="{c}"/>'
                    f'<text x="{150 + bw + 14}" y="{y}" fill="{TX}">{val}</text>')
    body.append(f'<text x="500" y="76" fill="{DIM}">top languages</text>')
    if placeholder or not langs:
        body.append(f'<text x="500" y="104" fill="{DIM}">syncing with GitHub...</text>')
    for i, (k, v) in enumerate(langs):
        y = 104 + i * 28
        pct = v / tot * 100
        c = cols[i % len(cols)]
        body.append(f'<text x="500" y="{y}" fill="{TX}">{e(k.replace("Jupyter Notebook", "Jupyter")[:11]).ljust(11)}</text>'
                    f'<rect x="602" y="{y - 12}" width="150" height="14" rx="3" fill="{EDGE}"/>'
                    f'<rect class="g" style="animation-delay:{i * .1:.1f}s" x="602" y="{y - 12}" width="{pct / 100 * 150:.0f}" height="14" rx="3" fill="{c}"/>'
                    f'<text x="764" y="{y}" fill="{DIM}">{pct:.1f}%</text>')
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    streak = "--" if placeholder else f'{d["streak"]}d'
    best = "--" if placeholder else f'{d["best"]}d'
    foot = (f'<text x="28" y="294" xml:space="preserve"><tspan fill="{DIM}">streak  </tspan><tspan fill="{MINT}">{streak}</tspan>'
            f'<tspan fill="{DIM}">    longest  </tspan><tspan fill="{CY}">{best}</tspan></text>'
            f'<text x="832" y="294" text-anchor="end" fill="{DIM}" style="font-size:12px">{"waiting for first sync" if placeholder else "synced " + now}</text>')
    H = 318
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub stats for {user}: repos, stars, followers, commits, streak and top languages">
<defs>{GRAD}</defs>
<style>text{{font-family:{FONT};font-size:15px}}{"".join(css)}</style>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}"/>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="url(#g)" stroke-width="1.5" opacity="0.85"/>
<text x="28" y="40" xml:space="preserve"><tspan fill="{MINT}">devansh@bharat</tspan><tspan fill="{DIM}">:</tspan><tspan fill="{CY}">~</tspan><tspan fill="{DIM}">$ </tspan><tspan fill="{TX}">htop --github</tspan></text>
<path d="M28 54H{W - 28}" stroke="{EDGE}"/>
{"".join(body)}
<path d="M28 266H{W - 28}" stroke="{EDGE}"/>
{foot}
</svg>'''

if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else "Devansh5150"
    path = os.path.join(os.path.dirname(__file__), "..", "assets", "stats.svg")
    if "--placeholder" in sys.argv:
        data = dict(repos=0, stars=0, followers=0, commits=0, contribs=0, streak=0, best=0, langs={})
        svg = render(data, user, True)
    elif "--mock" in sys.argv:
        data = dict(repos=14, stars=9, followers=21, commits=412, contribs=530, streak=6, best=19,
                    langs={"TypeScript": 52000, "Python": 31000, "JavaScript": 18000, "CSS": 9000, "HTML": 5000, "C": 3000})
        path = "/home/claude/build/stats-mock.svg"
        svg = render(data, user)
    else:
        svg = render(collect(user), user)
    open(path, "w").write(svg)
