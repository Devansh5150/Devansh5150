"""Writes one SVG card per project into assets/cards/. Edit PROJECTS, then run: python scripts/gen_cards.py"""
import html, os
from theme import *

PROJECTS = [
    ("tatvam", MG, "live", "Spiritual reflection engine",
     ["A digital space for self-reflection,", "bridging Indian scriptures with", "conversational AI and voice."],
     ["next.js", "supabase", "llms"]),
    ("ned", CY, "building", "Personal AI operating system",
     ["A voice-first desktop assistant that", "brings your workflows and AI into", "one workspace."],
     ["tauri", "react", "fastapi", "sqlite"]),
    ("beejmantra", MINT, "", "AI for agriculture",
     ["Multilingual farming platform with voice,", "crop-disease diagnosis and verifiable", "Fasal Certificates."],
     ["ai", "cv", "voice", "blockchain"]),
    ("finova", AMB, "building", "Business OS for MSMEs",
     ["Helps small businesses run everyday", "workflows with less friction, powered", "by automation and AI."],
     ["workflows", "automation", "ai"]),
]
W, H = 420, 196
e = lambda s: html.escape(s, quote=False)

def card(name, accent, status, tagline, desc, tags):
    pills, x = [], 24
    for t in tags:
        w = len(t) * 7.4 + 18
        pills.append(f'<rect x="{x:.0f}" y="156" width="{w:.0f}" height="24" rx="12" fill="{accent}" fill-opacity="0.10" stroke="{accent}" stroke-opacity="0.55"/>'
                     f'<text x="{x + w / 2:.0f}" y="172" text-anchor="middle" fill="{accent}" style="font-size:12px">{e(t)}</text>')
        x += w + 8
    st = ""
    if status:
        col = MINT if status == "live" else AMB
        st = (f'<circle class="pulse" cx="{W - 24 - len(status) * 7.2 - 12:.0f}" cy="33" r="4" fill="{col}"/>'
              f'<text x="{W - 24}" y="37" text-anchor="end" fill="{col}" style="font-size:12px">{status}</text>')
    d = "".join(f'<text x="24" y="{98 + i * 18}" fill="{TX}" fill-opacity="0.88" style="font-size:13px">{e(l)}</text>' for i, l in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}: {e(tagline)}">
<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0.15"/></linearGradient>
<radialGradient id="r" cx="1" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity="0.16"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>
<style>text{{font-family:{FONT}}}.pulse{{animation:p 2s ease-in-out infinite}}@keyframes p{{50%{{opacity:.25}}}}</style>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#r)"/>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="url(#a)" stroke-width="1.5"/>
<text x="24" y="37" style="font-size:17px;font-weight:700"><tspan fill="{DIM}">~/</tspan><tspan fill="{accent}">{name}</tspan></text>
{st}
<path d="M24 52H{W - 24}" stroke="{EDGE}"/>
<text x="24" y="74" fill="{accent}" style="font-size:13px">&gt; {e(tagline)}</text>
{d}
{"".join(pills)}
</svg>'''

out = os.path.join(os.path.dirname(__file__), "..", "assets", "cards")
os.makedirs(out, exist_ok=True)
for p in PROJECTS:
    open(os.path.join(out, p[0] + ".svg"), "w").write(card(*p))
