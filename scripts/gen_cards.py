"""Writes one SVG card per project into assets/cards/. Edit PROJECTS, then run: python scripts/gen_cards.py"""
import html, os
from theme import *

PROJECTS = [
    # name, accent, status, tagline, tags
    ("tatvam", MG, "live", "ai-powered spiritual reflection engine", ["next.js", "supabase", "llms"]),
    ("ned", CY, "building", "voice-first personal ai operating system", ["tauri", "react", "fastapi", "sqlite"]),
    ("beejmantra", MINT, "", "ai-powered agriculture platform", ["ai", "cv", "voice", "blockchain"]),
    ("finova", AMB, "building", "business operating system for msmes", ["workflows", "automation", "ai"]),
    ("lifecraft", MG, "", "ai-powered query intelligence", []),
    ("nep excellence", CY, "", "university evaluation and evidence platform", []),
    ("madat ai", MINT, "", "ai-powered shopify assistant", []),
    ("stock predictor", AMB, "", "time-series forecasting using arima", ["arima", "time-series"]),
    ("devufy", MG, "", "music streaming web application", []),
    ("eklavya", CY, "", "public transportation platform", []),
]
W, H = 420, 150
e = lambda s: html.escape(s, quote=False)

def wrapt(t, n=40):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); return lines

def card(name, accent, status, tagline, tags):
    pills, x = [], 24
    for t in tags:
        w = len(t) * 7.4 + 18
        pills.append(f'<rect x="{x:.0f}" y="108" width="{w:.0f}" height="24" rx="12" fill="{accent}" fill-opacity="0.10" stroke="{accent}" stroke-opacity="0.55"/>'
                     f'<text x="{x + w / 2:.0f}" y="124" text-anchor="middle" fill="{accent}" style="font-size:12px">{e(t)}</text>')
        x += w + 8
    st = ""
    if status:
        col = MINT if status == "live" else AMB
        st = (f'<circle class="pulse" cx="{W - 24 - len(status) * 7.2 - 12:.0f}" cy="33" r="4" fill="{col}"/>'
              f'<text x="{W - 24}" y="37" text-anchor="end" fill="{col}" style="font-size:12px">{status}</text>')
    d = "".join(f'<text x="24" y="{78 + i * 20}" fill="{TX}" style="font-size:14px">{e(l)}</text>' for i, l in enumerate(wrapt(tagline)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{e(name)}: {e(tagline)}">
<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0.15"/></linearGradient>
<radialGradient id="r" cx="1" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity="0.16"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>
<style>text{{font-family:{FONT}}}.pulse{{animation:p 2s ease-in-out infinite}}@keyframes p{{50%{{opacity:.25}}}}@media (prefers-reduced-motion:reduce){{.pulse{{animation:none}}}}</style>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#r)"/>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="url(#a)" stroke-width="1.5"/>
<text x="24" y="37" style="font-size:17px;font-weight:700"><tspan fill="{DIM}">~/</tspan><tspan fill="{accent}">{e(name)}</tspan></text>
{st}
<path d="M24 52H{W - 24}" stroke="{EDGE}"/>
{d}
{"".join(pills)}
</svg>'''

out = os.path.join(os.path.dirname(__file__), "..", "assets", "cards")
os.makedirs(out, exist_ok=True)
for p in PROJECTS:
    open(os.path.join(out, p[0].replace(" ", "-") + ".svg"), "w").write(card(*p))
