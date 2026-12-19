"""Writes assets/profile.svg: the terminal-style profile + projects. Edit PROFILE / PROJECTS, then run:
    python scripts/gen_profile.py"""
import html, os
from theme import *

PROMPT = [(MINT, "devansh@bharat"), (DIM, ":"), (MINT, "~"), (DIM, "$ ")]
PROFILE = [
    ("role", "ai engineer · product builder · founder"),
    ("education", "b.tech ai/ml · iilm university, gurugram"),
    ("languages", "python · c · javascript · typescript · sql"),
    ("stack", "next.js · react · vite · fastapi · tauri · tailwind · supabase"),
    ("ai & ml", "llms · rag · agentic ai · computer vision · predictive modelling · classification · clustering"),
    ("llm engineering", "fine-tuning · lora · qlora · embeddings · langchain · faiss · chroma"),
    ("voice & multimodal", "whisper · elevenlabs · sarvam ai · speech interfaces · deepface · opencv"),
    ("data & computing", "numpy · pandas · scikit-learn · matplotlib · statsmodels · arima"),
    ("cloud & infra", "azure · firebase · vercel · sqlite · postgresql"),
    ("dev tools", "git · github · vscode · blender · antigravity"),
]
PROJECTS = [
    ("tatvam", "ai-powered spiritual reflection engine"),
    ("ned", "voice-first personal ai operating system"),
    ("beejmantra", "ai-powered agriculture platform"),
    ("finova", "business operating system for msmes"),
    ("lifecraft", "ai-powered query intelligence"),
    ("nep excellence", "university evaluation and evidence platform"),
    ("madat ai", "ai-powered shopify assistant"),
    ("stock predictor", "time-series forecasting using arima"),
    ("devufy", "music streaming web application"),
    ("eklavya", "public transportation platform"),
]
W, CW, LH, X = 900, 9.0, 25, 32
LABEL_W, WRAP = 20, 72          # label column (chars), value wrap width (chars)
e = lambda s: html.escape(s, quote=False)

def wrap(value):
    items, lines, cur = value.split(" · "), [], []
    for it in items:
        if cur and len(" · ".join(cur + [it])) > WRAP:
            lines.append(cur); cur = []
        cur.append(it)
    lines.append(cur)
    return lines

def val_tspans(items, more):
    sep = f'<tspan fill="{DIM}"> · </tspan>'
    t = sep.join(f'<tspan fill="{TX}">{e(i)}</tspan>' for i in items)
    return t + (f'<tspan fill="{DIM}"> ·</tspan>' if more else "")

def prompt(cmd=""):
    p = "".join(f'<tspan fill="{c}">{e(t)}</tspan>' for c, t in PROMPT)
    return p + (f'<tspan fill="{TX}">{e(cmd)}</tspan>' if cmd else "")

out, y, step = [], 44, 0
pw = sum(len(t) for _, t in PROMPT) * CW

# command 1 (typed)
n1 = len("cat profile")
out.append(f'<text x="{X}" y="{y}" xml:space="preserve">{prompt()}</text>')
out.append(f'<clipPath id="t1"><rect class="k" x="{X + pw}" y="{y - 17}" width="{n1 * CW + 4:.0f}" height="24"/></clipPath>'
           f'<g clip-path="url(#t1)"><text x="{X + pw}" y="{y}" fill="{TX}">cat profile</text></g>')
y += 14
out.append(f'<path d="M{X} {y}H{W - X}" stroke="{EDGE}"/>')
y += 12 + LH - 6
delay = 1.1
for label, value in PROFILE:
    lines = wrap(value)
    out.append(f'<g class="r" style="animation-delay:{delay:.2f}s">')
    for i, items in enumerate(lines):
        if i == 0:
            out.append(f'<text x="{X}" y="{y}" fill="{MINT}" xml:space="preserve">{e(label.ljust(LABEL_W))}</text>')
        out.append(f'<text x="{X + LABEL_W * CW}" y="{y}" xml:space="preserve">{val_tspans(items, i < len(lines) - 1)}</text>')
        y += LH
    out.append('</g>')
    delay += 0.14
y += 4
out.append(f'<path d="M{X} {y - LH + 8}H{W - X}" stroke="{EDGE}" stroke-dasharray="2 5"/>')
y += 8
out.append(f'<g class="r" style="animation-delay:{delay + 0.2:.2f}s"><text x="{X}" y="{y}" xml:space="preserve">{prompt("ls projects/")}</text></g>')
delay += 0.5
y += LH + 4
NW = 18
for name, desc in PROJECTS:
    out.append(f'<g class="r" style="animation-delay:{delay:.2f}s"><text x="{X}" y="{y}" xml:space="preserve">'
               f'<tspan fill="{MINT}">{e(name.ljust(NW))}</tspan><tspan fill="{DIM}">— </tspan><tspan fill="{TX}">{e(desc)}</tspan></text></g>')
    y += LH; delay += 0.11
y += 10
out.append(f'<g class="r" style="animation-delay:{delay + 0.2:.2f}s"><text x="{X}" y="{y}" xml:space="preserve">{prompt()}</text>'
           f'<rect class="cur" x="{X + pw}" y="{y - 14}" width="9" height="18" fill="{MINT}"/></g>')
H = y + 26

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal profile of Devansh Datta: AI engineer, product builder, founder. Skills across languages, frameworks, AI, LLM engineering, voice AI, data, cloud and tools, followed by ten projects.">
<style>
text{{font-family:{FONT};font-size:15px}}
.k{{animation:ty .9s steps(11) .25s both}}@keyframes ty{{from{{width:0}}}}
.r{{animation:rv .45s ease-out both}}@keyframes rv{{from{{opacity:0;transform:translateY(5px)}}}}
.cur{{animation:bl 1.1s steps(1) infinite}}@keyframes bl{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.k,.r,.cur{{animation:none}}}}
</style>
<rect width="{W}" height="{H}" rx="10" fill="{BG}"/>
{"".join(out)}
</svg>'''
open(os.path.join(os.path.dirname(__file__), "..", "assets", "profile.svg"), "w").write(svg)
