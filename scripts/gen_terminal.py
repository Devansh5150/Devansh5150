import html, os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets")
FONT="ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,'Liberation Mono',monospace"
BG="#0b0f14"; EDGE="#1f2a37"; MINT="#5af78e"; CY="#57c7ff"; MG="#ff6ac1"; TX="#e6edf3"; DIM="#7d8da1"; AMB="#f3f99d"
CW=9.0  # char width at 15px
def esc(s): return html.escape(s, quote=False)

def hero():
    W,H=860,404
    cycle=18.0
    # (kind, segments[(color,text)], start_s, type_dur)
    P=[(MINT,"devansh@bharat"),(DIM,":"),(CY,"~"),(DIM,"$ ")]
    lines=[
      ("cmd","whoami",0.6,0.8),
      ("out",[(MG,"devansh datta"),(DIM,"  —  "),(TX,"ai engineer · product builder · founder")],1.6,0),
      ("cmd","cat identity.txt",2.6,1.1),
      ("out",[(DIM,"edu      "),(TX,"b.tech ai/ml · iilm university, gurugram")],3.8,0),
      ("out",[(DIM,"langs    "),(TX,"python · c · javascript · typescript · sql")],4.1,0),
      ("out",[(DIM,"focus    "),(TX,"llms · rag · agentic ai · computer vision · voice ai")],4.4,0),
      ("cmd","ls projects/",5.6,0.9),
      ("out",[(CY,"tatvam/  ned/  beejmantra/  finova/  lifecraft/")],6.7,0),
      ("out",[(CY,"nep-excellence/  madat-ai/  stock-predictor/  devufy/  eklavya/")],7.0,0),
      ("cmd","echo $MOTTO",8.2,0.9),
      ("out",[(AMB,"code is my craft. curiosity is my compass.")],9.3,0),
    ]
    x0,y0,dy=28,96,24
    css=[f"text{{font-family:{FONT};font-size:15px}}",
         ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}",
         ".sc{animation:scan 6s linear infinite}@keyframes scan{from{transform:translateY(-40px)}to{transform:translateY(%d px)}}"%(H),
         "@media (prefers-reduced-motion:reduce){[class^=p],[class^=o],.fp{animation:none!important;opacity:1!important}[class^=k]{animation:none!important;width:860px!important}.cur,.sc{animation:none!important}}"]
    body=[]; defs=[]
    pw=sum(len(t) for _,t in P)*CW
    y=y0; last_y=y0
    for i,(kind,content,start,dur) in enumerate(lines):
        s=start/cycle*100
        if kind=="cmd":
            n=len(content); full=n*CW+4
            e=(start+dur)/cycle*100
            defs.append(f'<clipPath id="c{i}"><rect class="k{i}" x="{x0+pw}" y="{y-16}" width="0" height="22"/></clipPath>')
            css.append(f".k{i}{{animation:k{i} {cycle}s linear infinite}}@keyframes k{i}{{0%,{s:.2f}%{{width:0}}{e:.2f}%,96%{{width:{full:.0f}px}}100%{{width:0}}}}")
            # prompt appears at start
            css.append(f".p{i}{{animation:v{i} {cycle}s linear infinite;opacity:0}}@keyframes v{i}{{0%,{max(s-0.1,0):.2f}%{{opacity:0}}{s:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
            ps="".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c,t in P)
            body.append(f'<text class="p{i}" x="{x0}" y="{y}" xml:space="preserve">{ps}</text>')
            body.append(f'<g clip-path="url(#c{i})"><text x="{x0+pw}" y="{y}" fill="{TX}" xml:space="preserve">{esc(content)}</text></g>')
            last_y=y; cur_x=x0+pw+n*CW
        else:
            css.append(f".o{i}{{animation:o{i} {cycle}s linear infinite;opacity:0}}@keyframes o{i}{{0%,{max(s-0.1,0):.2f}%{{opacity:0}}{s:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
            seg="".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c,t in content)
            body.append(f'<text class="o{i}" x="{x0}" y="{y}" xml:space="preserve">{seg}</text>')
        y+=dy
    # final prompt with blinking cursor
    s=10.6/cycle*100
    css.append(f".fp{{animation:fp {cycle}s linear infinite;opacity:0}}@keyframes fp{{0%,{s-0.1:.2f}%{{opacity:0}}{s:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")
    ps="".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c,t in P)
    body.append(f'<g class="fp"><text x="{x0}" y="{y}" xml:space="preserve">{ps}</text><rect class="cur" x="{x0+pw}" y="{y-13}" width="9" height="17" fill="{MINT}"/></g>')
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal session: whoami, devansh datta, ai engineer, builder, founder">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{MINT}"/><stop offset="0.5" stop-color="{CY}"/><stop offset="1" stop-color="{MG}"/></linearGradient>
<radialGradient id="glow" cx="0.15" cy="0" r="1"><stop offset="0" stop-color="{CY}" stop-opacity="0.12"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>
<clipPath id="win"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14"/></clipPath>
{"".join(defs)}
</defs>
<style>{"".join(css)}</style>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#glow)"/>
<g clip-path="url(#win)"><rect class="sc" x="0" y="0" width="{W}" height="36" fill="{CY}" opacity="0.035"/></g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="url(#g)" stroke-width="1.5" opacity="0.85"/>
<path d="M1 44H{W-1}" stroke="{EDGE}"/>
<circle cx="26" cy="22" r="5.5" fill="none" stroke="{MG}" stroke-width="1.5"/><circle cx="46" cy="22" r="5.5" fill="none" stroke="{AMB}" stroke-width="1.5"/><circle cx="66" cy="22" r="5.5" fill="none" stroke="{MINT}" stroke-width="1.5"/>
<text x="{W/2}" y="27" text-anchor="middle" fill="{DIM}" style="font-size:13px" font-family="{FONT}">devansh — zsh — 96×24</text>
{"".join(body)}
</svg>'''
    open(os.path.join(ROOT,"terminal-hero.svg"),"w").write(svg)

def fetch():
    W=860
    art=["  ____  ____  ",
         " |  _ \\|  _ \\ ",
         " | | | | | | |",
         " | |_| | |_| |",
         " |____/|____/ "]
    rows=[("role","ai engineer · product builder · founder"),
          ("edu","b.tech ai/ml · iilm university, gurugram"),
          ("langs","python · c · javascript · typescript · sql"),
          ("stack","next.js · react · vite · fastapi · tauri · tailwind · supabase"),
          ("ai/ml","llms · rag · agentic ai · computer vision · predictive modelling · classification · clustering"),
          ("llm","fine-tuning · lora · qlora · embeddings · langchain · faiss · chroma"),
          ("voice","whisper · elevenlabs · sarvam ai · speech interfaces · deepface · opencv"),
          ("data","numpy · pandas · scikit-learn · matplotlib · statsmodels · arima"),
          ("cloud","azure · firebase · vercel · sqlite · postgresql"),
          ("tools","git · github · vscode · blender · antigravity")]
    def wrap(v,n=50):
        items,lines,cur=v.split(" · "),[],[]
        for it in items:
            if cur and len(" · ".join(cur+[it]))>n: lines.append(" · ".join(cur)+" ·"); cur=[]
            cur.append(it)
        lines.append(" · ".join(cur)); return lines
    out=[f"text{{font-family:{FONT};font-size:15px}}",
         ".f{opacity:0;animation:in .5s ease-out forwards}@keyframes in{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}"]
    t=[]
    ax,ay=34,112
    for i,l in enumerate(art):
        t.append(f'<text class="f" style="animation-delay:{0.1*i:.1f}s" x="{ax}" y="{ay+i*20}" fill="{MINT}" xml:space="preserve">{esc(l)}</text>')
    ix,iy,lh=250,100,22
    n=0
    t.append(f'<text class="f" style="animation-delay:0.3s" x="{ix}" y="{iy}" xml:space="preserve"><tspan fill="{MG}">devansh</tspan><tspan fill="{DIM}">@</tspan><tspan fill="{CY}">bharat</tspan></text>')
    t.append(f'<text class="f" style="animation-delay:0.4s" x="{ix}" y="{iy+lh}" fill="{DIM}">--------------</text>')
    y=iy+2*lh+lh
    for i,(k,v) in enumerate(rows):
        d=0.5+0.12*i
        for j,line in enumerate(wrap(v)):
            lab=f'<tspan fill="{MINT}">{k}</tspan>' if j==0 else ""
            t.append(f'<text class="f" style="animation-delay:{d:.2f}s" x="{ix}" y="{y}" xml:space="preserve">{lab}</text>'
                     f'<text class="f" style="animation-delay:{d:.2f}s" x="{ix+80}" y="{y}" fill="{TX}" xml:space="preserve">{esc(line)}</text>')
            y+=lh
    cols=["#0b0f14","#ff5c57","#5af78e","#f3f99d","#57c7ff","#ff6ac1","#9aedfe","#e6edf3"]
    sw="".join(f'<rect class="f" style="animation-delay:{2.0+0.06*i:.2f}s" x="{ix+i*34}" y="{y+4}" width="30" height="18" rx="3" fill="{c}" stroke="{EDGE}"/>' for i,c in enumerate(cols))
    H=y+50
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="neofetch style profile: AI engineer, product builder, founder. Languages, stack, AI and ML, LLM engineering, voice AI, data, cloud and tools.">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{MINT}"/><stop offset="0.5" stop-color="{CY}"/><stop offset="1" stop-color="{MG}"/></linearGradient></defs>
<style>{"".join(out)}@media (prefers-reduced-motion:reduce){{.f{{animation:none;opacity:1}}}}</style>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{BG}"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="url(#g)" stroke-width="1.5" opacity="0.85"/>
<text x="28" y="40" font-family="{FONT}" style="font-size:15px" xml:space="preserve"><tspan fill="{MINT}">devansh@bharat</tspan><tspan fill="{DIM}">:</tspan><tspan fill="{CY}">~</tspan><tspan fill="{DIM}">$ </tspan><tspan fill="{TX}">neofetch</tspan></text>
{"".join(t)}
{sw}
</svg>'''
    open(os.path.join(ROOT,"neofetch.svg"),"w").write(svg)
hero(); fetch()
