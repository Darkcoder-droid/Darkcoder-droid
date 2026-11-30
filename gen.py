from xml.sax.saxutils import escape as E
import math

BG="#0a0c10"; PANEL="#0f131a"; AMBER="#ffb000"; CYAN="#5ef2d6"; RED="#ff4d5e"; DIM="#6b7685"; TXT="#d5dbe4"
MONO="'SF Mono','JetBrains Mono',Menlo,Consolas,'Courier New',monospace"

def wrap(w,h,body,defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{MONO}">\n<defs>{defs}</defs>\n{body}\n</svg>\n'

GLOW='<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
GRID=f'<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.035"/></pattern>'

# ---------------- HERO ----------------
def hero():
    W,H=1000,320
    defs=GLOW+GRID+f'''
<linearGradient id="band" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity="0"/><stop offset="0.5" stop-color="{AMBER}" stop-opacity="0.09"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
<clipPath id="t1"><rect x="60" y="202" width="0" height="22"><animate attributeName="width" from="0" to="640" dur="2.2s" begin="0.4s" fill="freeze"/></rect></clipPath>
<clipPath id="t2"><rect x="60" y="226" width="0" height="22"><animate attributeName="width" from="0" to="640" dur="2.2s" begin="2.6s" fill="freeze"/></rect></clipPath>
<clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath>'''
    b=f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>'
    # top bar
    b+=f'<text x="60" y="40" font-size="12" fill="{DIM}" letter-spacing="2">SHASHANK.SAV  ·  SLOT 01  ·  AUTOSAVE ON</text>'
    b+=f'<circle cx="{W-150}" cy="36" r="4" fill="{RED}"><animate attributeName="opacity" values="1;0.15;1" dur="1.6s" repeatCount="indefinite"/></circle><text x="{W-140}" y="40" font-size="12" fill="{RED}" letter-spacing="2">REC</text>'
    b+=f'<line x1="60" y1="54" x2="{W-60}" y2="54" stroke="{DIM}" stroke-opacity="0.35"/>'
    # title
    b+=f'<text x="60" y="124" font-size="70" font-weight="800" fill="{AMBER}" filter="url(#glow)" letter-spacing="2">SHASHANK</text>'
    b+=f'<text x="60" y="190" font-size="70" font-weight="800" fill="none" stroke="{AMBER}" stroke-width="1.6" letter-spacing="2">KONTIKAL<animate attributeName="stroke-opacity" values="1;0.55;1" dur="4s" repeatCount="indefinite"/></text>'
    b+=f'<rect x="{60+8*2+8*42+14}" y="140" width="16" height="50" fill="{AMBER}"><animate attributeName="opacity" values="1;0" dur="0.9s" calcMode="discrete" repeatCount="indefinite"/></rect>'
    # typed lines
    b+=f'<g clip-path="url(#t1)"><text x="60" y="218" font-size="14" fill="{CYAN}">&gt; physics-informed ML · reinforcement learning · human-in-the-loop AI</text></g>'
    b+=f'<g clip-path="url(#t2)"><text x="60" y="242" font-size="14" fill="{TXT}">&gt; B.E. CSE (AI &amp; DS) · Bengaluru · open to collabs &amp; internships</text></g>'
    # radar
    cx,cy,r=830,140,78
    b+=f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{CYAN}" stroke-opacity="0.5"/>'
    for k in (0.66,0.33):
        b+=f'<circle cx="{cx}" cy="{cy}" r="{r*k}" fill="none" stroke="{CYAN}" stroke-opacity="0.22"/>'
    b+=f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{CYAN}" stroke-opacity="0.22"/><line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{CYAN}" stroke-opacity="0.22"/>'
    b+=f'<g><path d="M{cx} {cy} L{cx+r} {cy} A{r} {r} 0 0 0 {cx+r*math.cos(-0.6):.1f} {cy+r*math.sin(-0.6):.1f} Z" fill="{CYAN}" fill-opacity="0.18"/><line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{CYAN}" stroke-width="1.5"/><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="6s" repeatCount="indefinite"/></g>'
    pts=[(0.2,0.3),(0.55,2.1),(0.8,0.9),(0.35,4.0),(0.7,5.3),(0.9,3.3),(0.15,5.8),(0.6,3.2),(0.45,1.2),(0.85,4.6),(0.3,2.9)]
    for i,(rr,a) in enumerate(pts):
        x=cx+r*rr*math.cos(a); y=cy+r*rr*math.sin(a)
        b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{AMBER}"><animate attributeName="r" values="2;5;2" dur="3s" begin="{i*0.27:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0.3;1" dur="3s" begin="{i*0.27:.2f}s" repeatCount="indefinite"/></circle>'
    b+=f'<text x="{cx}" y="{cy+r+22}" font-size="10" fill="{DIM}" text-anchor="middle" letter-spacing="1.5">12.97°N 77.59°E · 11 STATIONS</text></g>'
    # stat chips
    chips=[("−38.2%","MAE vs baseline",AMBER),("8.09 ms","per step · CPU",CYAN),("32","releases shipped",AMBER),("42 ★","AttendMate 2.0",CYAN)]
    for i,(big,small,c) in enumerate(chips):
        x=60+i*225
        b+=f'<rect x="{x}" y="264" width="205" height="40" rx="6" fill="{PANEL}" stroke="{c}" stroke-opacity="0.45"/>'
        b+=f'<text x="{x+14}" y="290" font-size="18" font-weight="700" fill="{c}">{E(big)}</text><text x="{x+14+len(big)*11+10}" y="289" font-size="10.5" fill="{DIM}">{E(small)}</text>'
    # scan band + frame
    b+=f'<rect x="0" y="-60" width="{W}" height="60" fill="url(#band)"><animateTransform attributeName="transform" type="translate" from="0 0" to="0 {H+60}" dur="5s" repeatCount="indefinite"/></rect></g>'
    b+=f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{AMBER}" stroke-opacity="0.4"/>'
    return wrap(W,H,b,defs)

# ---------------- QUEST CARD ----------------
def card(num,kind,title,lines,stat,sub,tags,color,w=490,h=236):
    defs=f'<clipPath id="f"><rect width="{w}" height="{h}" rx="12"/></clipPath>'
    b=f'<rect width="{w}" height="{h}" rx="12" fill="{PANEL}"/><rect width="{w}" height="{h}" rx="12" fill="{BG}" opacity="0.0"/>'
    b+=f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="none" stroke="{color}" stroke-opacity="0.25"/>'
    b+=f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="none" stroke="{color}" stroke-width="1.6" stroke-dasharray="46 {int(2*(w+h))}" ><animate attributeName="stroke-dashoffset" from="0" to="-{int(2*(w+h))+46}" dur="7s" repeatCount="indefinite"/></rect>'
    b+=f'<text x="22" y="34" font-size="11" fill="{DIM}" letter-spacing="2">{E(num)}</text>'
    kw=len(kind)*7.4+22
    b+=f'<rect x="{w-22-kw}" y="19" width="{kw}" height="22" rx="11" fill="{color}" fill-opacity="0.13" stroke="{color}" stroke-opacity="0.6"/><text x="{w-22-kw/2}" y="34" font-size="10.5" fill="{color}" text-anchor="middle" letter-spacing="1.5">{E(kind)}</text>'
    b+=f'<text x="22" y="72" font-size="25" font-weight="800" fill="{color}" letter-spacing="1">{E(title)}</text>'
    for i,l in enumerate(lines):
        b+=f'<text x="22" y="{102+i*19}" font-size="12.5" fill="{TXT}">{E(l)}</text>'
    yb=h-58
    b+=f'<line x1="22" y1="{yb}" x2="{w-22}" y2="{yb}" stroke="{DIM}" stroke-opacity="0.3" stroke-dasharray="3 4"/>'
    b+=f'<text x="22" y="{h-27}" font-size="21" font-weight="800" fill="{color}">{E(stat)}</text>'
    b+=f'<text x="22" y="{h-12}" font-size="10.5" fill="{DIM}">{E(sub)}</text>'
    b+=f'<text x="{w-22}" y="{h-14}" font-size="10.5" fill="{DIM}" text-anchor="end" letter-spacing="1">{E(tags)}</text>'
    return wrap(w,h,b,defs)

# ---------------- LOADOUT ----------------
def loadout():
    W,H=1000,250
    defs=GLOW+GRID
    b=f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{DIM}" stroke-opacity="0.35"/>'
    def node(x,tag,name,c,specs,role):
        s=f'<rect x="{x}" y="26" width="420" height="198" rx="10" fill="{PANEL}" stroke="{c}" stroke-opacity="0.5"/>'
        s+=f'<text x="{x+20}" y="54" font-size="11" fill="{c}" letter-spacing="2">{tag}</text>'
        s+=f'<circle cx="{x+396}" cy="50" r="4" fill="{c}"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/></circle>'
        s+=f'<text x="{x+20}" y="84" font-size="19" font-weight="800" fill="{TXT}">{E(name)}</text>'
        for i,(k,v,frac) in enumerate(specs):
            y=108+i*24
            s+=f'<text x="{x+20}" y="{y+9}" font-size="11" fill="{DIM}">{k}</text><text x="{x+82}" y="{y+9}" font-size="11.5" fill="{TXT}">{E(v)}</text>'
            s+=f'<rect x="{x+250}" y="{y}" width="150" height="9" rx="4" fill="#1a2029"/><rect x="{x+250}" y="{y}" width="0" height="9" rx="4" fill="{c}"><animate attributeName="width" from="0" to="{150*frac:.0f}" dur="1.4s" begin="{0.2+i*0.2}s" fill="freeze"/></rect>'
        for i,l in enumerate(role):
            s+=f'<text x="{x+20}" y="{190+i*16}" font-size="11" fill="{c}" fill-opacity="0.9">{E(l)}</text>'
        return s
    b+=node(30,"NODE_01 // FORGE","MacBook Pro 14″ · M1 Pro",AMBER,[("MEM","32 GB unified",1.0),("SSD","512 GB",0.25),("GPU","Apple MPS",0.55)],["› PyTorch MPS prototyping · Flutter / Android","› FastAPI + Next.js · UI polish"])
    b+=node(550,"NODE_02 // CUDA","Legion Y740 · RTX 2070",CYAN,[("RAM","32 GB",1.0),("SSD","2 TB",1.0),("VRAM","8 GB",0.4)],["› CUDA training · Recurrent PPO runs","› computer vision · Windows / WSL + Docker"])
    # link
    b+=f'<line x1="450" y1="125" x2="550" y2="125" stroke="{DIM}" stroke-width="1.5" stroke-dasharray="5 5"><animate attributeName="stroke-dashoffset" from="0" to="-20" dur="1s" repeatCount="indefinite"/></line>'
    b+=f'<text x="500" y="112" font-size="9.5" fill="{DIM}" text-anchor="middle" letter-spacing="1">SYNC</text><text x="500" y="146" font-size="9.5" fill="{DIM}" text-anchor="middle">mac / win</text>'
    return wrap(W,H,b,defs)

# ---------------- FOOTER ----------------
def footer():
    W,H=1000,130
    defs=GLOW+GRID
    b=f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/><rect width="{W}" height="{H}" rx="14" fill="url(#grid)"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="none" stroke="{AMBER}" stroke-opacity="0.4"/>'
    b+=f'<text x="{W/2}" y="62" font-size="30" font-weight="800" fill="{AMBER}" text-anchor="middle" filter="url(#glow)" letter-spacing="6">PRESS START TO COLLABORATE<animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/></text>'
    b+=f'<text x="{W/2}" y="92" font-size="12" fill="{DIM}" text-anchor="middle" letter-spacing="2">PLAYER 2 SLOT: OPEN  ·  INTERNSHIPS · BUILDS · WEIRD IDEAS</text>'
    b+=f'<text x="{W/2}" y="115" font-size="10" fill="{RED}" fill-opacity="0.8" text-anchor="middle" letter-spacing="2">PSST. TYPE  IDKFA  FOR ALL KEYS</text>'
    return wrap(W,H,b,defs)

open("assets/hero.svg","w").write(hero())
open("assets/loadout.svg","w").write(loadout())
open("assets/footer.svg","w").write(footer())

cards=[
 ("aerograph","QUEST 01 · MAIN STORY","SOLO","AEROGRAPH",
  ["Physics-informed spatio-temporal GNN (WindSTGNN) in pure","PyTorch. Live OpenAQ v3 + Open-Meteo ingestion, FastAPI","backend and a MapLibre 3D WebGL UI. Built end to end.","Beats temporal-only baselines across 11 Bengaluru stations."],
  "−38.2% MAE","7.82 vs 12.65 µg/m³  ·  R² = 0.879","PYTORCH · FASTAPI · MAPLIBRE",AMBER,980,222),
 ("idkfa","QUEST 02","TEAM","IDKFA",
  ["EgoMap-Landmark Recurrent Policy (1.9M params),","trained with custom truncated-BPTT Recurrent PPO","over 2.5M steps on ViZDoom."],
  "8.09 ms/step","single-thread CPU inference","PYTORCH · RL · VIZDOOM",CYAN,490,222),
 ("splic","QUEST 03","TEAM","SPLIC STUDIO",
  ["Indic short-form auto-editor. Sarvam Saaras v4 Romanized","STT, Sarvam-105B director cuts, local U2Net sticker","background removal, in-browser WebCodecs MP4 export."],
  "HW-ACCEL EXPORT","WebCodecs MP4, in the browser","SARVAM · U2NET · WEBCODECS",CYAN,490,222),
 ("attendmate","QUEST 04","DUO","ATTENDMATE 2.0",
  ["Offline-first Flutter attendance + bunk calculator.","25 m Google Maps geofencing, Google/device calendar","sync, SQLite storage. Co-built with a friend."],
  "42 ★  ·  32 releases","shipped on GitHub","FLUTTER · SQLITE · MAPS",RED,490,222),
 ("kelsa","QUEST 05","SOLO","KELSA.AI",
  ["Self-hosted career copilot for students: tracks skills,","applications, resume feedback and advisor chats.","Local JSON storage, isolated per-user sessions."],
  "SELF-HOSTED","local-first, automation-friendly","FASTAPI · PYTHON",AMBER,490,222),
 ("whyfi","QUEST 06","SOLO","WHY.FI",
  ["Webcam emotion-mimic arcade game: match the target","facial expression live, scored in real time via MediaPipe.","Pixel-art UI, WebSocket-driven FastAPI backend."],
  "REAL-TIME","MediaPipe face scoring","FASTAPI · REACT · MEDIAPIPE",AMBER,490,222),
]
for fn,num,kind,title,lines,stat,sub,tags,c,w,h in cards:
    open(f"assets/q-{fn}.svg","w").write(card(num,kind,title,lines,stat,sub,tags,c,w,h))

# side quests (classified)
open("assets/q-side.svg","w").write(card("SIDE QUESTS · BENCH","[ CLASSIFIED ]","SIGNAL + GLOVE",
 ["sign-language-glove: flex sensors + ML inference,","real-time ASL mapped to spoken output.","lora-mesh-comm: off-grid LoRa mesh for low-latency edge comms."],
 "NOT OPEN-SOURCED","bench prototypes, ask me for a demo","IOT · LORA · C",DIM,980,200))
