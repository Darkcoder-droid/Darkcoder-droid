import os

os.makedirs("assets", exist_ok=True)

# 16-bit SNES / GBA RPG Palette
BG      = "#14151c"   # Deep cartridge dark
PANEL   = "#1e202c"   # Dialogue box interior
PANEL2  = "#292c3c"   # Recessed slot interior
BORDER  = "#0b0c10"   # Outer pixel outline
LIGHT   = "#4c526b"   # Bevel top-left highlight
SHADE   = "#12131a"   # Bevel bottom-right shadow
CREAM   = "#f2e8cf"   # Primary pixel text
MUTED   = "#8b93af"   # Secondary pixel text
GOLD    = "#f4b41b"   # Main quest / highlights
GREEN   = "#38b764"   # Solo / XP / HP full
CYAN    = "#41a6f6"   # Team / Mana / Data
RED     = "#e43b44"   # Duo / Alerts / Doom
PURPLE  = "#a95aec"   # Side quests / Secret

# Crisp 5x7 Pixel Bitmap Font (uppercase, digits, symbols)
FONT = {
    'A': ["01110","10001","10001","11111","10001","10001","10001"],
    'B': ["11110","10001","10001","11110","10001","10001","11110"],
    'C': ["01111","10000","10000","10000","10000","10000","01111"],
    'D': ["11110","10001","10001","10001","10001","10001","11110"],
    'E': ["11111","10000","10000","11110","10000","10000","11111"],
    'F': ["11111","10000","10000","11110","10000","10000","10000"],
    'G': ["01111","10000","10000","10111","10001","10001","01111"],
    'H': ["10001","10001","10001","11111","10001","10001","10001"],
    'I': ["11111","00100","00100","00100","00100","00100","11111"],
    'J': ["00111","00010","00010","00010","10010","10010","01100"],
    'K': ["10001","10010","10100","11000","10100","10010","10001"],
    'L': ["10000","10000","10000","10000","10000","10000","11111"],
    'M': ["10001","11011","10101","10101","10001","10001","10001"],
    'N': ["10001","11001","10101","10011","10001","10001","10001"],
    'O': ["01110","10001","10001","10001","10001","10001","01110"],
    'P': ["11110","10001","10001","11110","10000","10000","10000"],
    'Q': ["01110","10001","10001","10001","10101","10010","01101"],
    'R': ["11110","10001","10001","11110","10100","10010","10001"],
    'S': ["01111","10000","10000","01110","00001","00001","11110"],
    'T': ["11111","00100","00100","00100","00100","00100","00100"],
    'U': ["10001","10001","10001","10001","10001","10001","01110"],
    'V': ["10001","10001","10001","10001","10001","01010","00100"],
    'W': ["10001","10001","10001","10101","10101","11011","10001"],
    'X': ["10001","10001","01010","00100","01010","10001","10001"],
    'Y': ["10001","10001","01010","00100","00100","00100","00100"],
    'Z': ["11111","00001","00010","00100","01000","10000","11111"],
    '0': ["01110","10011","10101","10101","11001","10001","01110"],
    '1': ["00100","01100","00100","00100","00100","00100","01110"],
    '2': ["01110","10001","00001","00110","01000","10000","11111"],
    '3': ["11110","00001","00001","01110","00001","00001","11110"],
    '4': ["00010","00110","01010","10010","11111","00010","00010"],
    '5': ["11111","10000","11110","00001","00001","10001","01110"],
    '6': ["01110","10000","11110","10001","10001","10001","01110"],
    '7': ["11111","00001","00010","00100","01000","01000","01000"],
    '8': ["01110","10001","10001","01110","10001","10001","01110"],
    '9': ["01110","10001","10001","01111","00001","00001","01110"],
    ':': ["00000","00100","00100","00000","00100","00100","00000"],
    '.': ["00000","00000","00000","00000","00000","00110","00110"],
    ',': ["00000","00000","00000","00000","00000","00100","01000"],
    '-': ["00000","00000","00000","11111","00000","00000","00000"],
    '+': ["00000","00100","00100","11111","00100","00100","00000"],
    '/': ["00001","00010","00010","00100","01000","01000","10000"],
    '(': ["00010","00100","01000","01000","01000","00100","00010"],
    ')': ["01000","00100","00010","00010","00010","00100","01000"],
    '[': ["01110","01000","01000","01000","01000","01000","01110"],
    ']': ["01110","00010","00010","00010","00010","00010","01110"],
    '>': ["10000","01000","00100","00010","00100","01000","10000"],
    '<': ["00010","00100","01000","10000","01000","00100","00010"],
    '=': ["00000","00000","11111","00000","11111","00000","00000"],
    '%': ["11001","11010","00100","00100","01011","10011","00000"],
    '&': ["01100","10010","10100","01000","10101","10010","01101"],
    '!': ["00100","00100","00100","00100","00100","00000","00100"],
    '?': ["01110","10001","00010","00100","00100","00000","00100"],
    '*': ["00000","00100","10101","01110","10101","00100","00000"],
    '#': ["01010","11111","01010","01010","11111","01010","00000"],
    '_': ["00000","00000","00000","00000","00000","00000","11111"],
    '·': ["00000","00000","00000","00110","00110","00000","00000"],
    ' ': ["00000","00000","00000","00000","00000","00000","00000"],
}

def px_text(text, x, y, scale=2, color=CREAM, shadow=None, align="left"):
    text = text.upper()
    char_w = 6 * scale
    total_w = len(text) * char_w - scale if text else 0
    if align == "center":
        x = int(x - total_w // 2)
    elif align == "right":
        x = int(x - total_w)

    out = []
    def render_pass(ox, oy, fill):
        rects = []
        cx = ox
        for ch in text:
            glyph = FONT.get(ch, FONT[' '])
            for r, row in enumerate(glyph):
                c = 0
                while c < 5:
                    if row[c] == '1':
                        run = 1
                        while c + run < 5 and row[c + run] == '1':
                            run += 1
                        rects.append(f'<rect x="{cx + c*scale}" y="{oy + r*scale}" width="{run*scale}" height="{scale}"/>')
                        c += run
                    else:
                        c += 1
            cx += char_w
        return f'<g fill="{fill}">' + "".join(rects) + '</g>'

    if shadow:
        out.append(render_pass(x + scale, y + scale, shadow))
    out.append(render_pass(x, y, color))
    return "".join(out)

def px_sprite(rows, palette, x, y, scale=4):
    rects = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch != '.' and ch in palette:
                run = 1
                while c + run < len(row) and row[c + run] == ch:
                    run += 1
                rects.append(f'<rect x="{x + c*scale}" y="{y + r*scale}" width="{run*scale}" height="{scale}" fill="{palette[ch]}"/>')
                c += run
            else:
                c += 1
    return "".join(rects)

def rpg_box(x, y, w, h, accent=GOLD, fill=PANEL):
    # Stepped pixel-corner SNES/GBA window frame (no border-radius)
    p = 4
    s = [
        # Hard drop shadow
        f'<rect x="{x+p}" y="{y+p}" width="{w}" height="{h}" fill="{BORDER}"/>',
        # Outer dark border
        f'<rect x="{x+p}" y="{y}" width="{w-2*p}" height="{h}" fill="{BORDER}"/>',
        f'<rect x="{x}" y="{y+p}" width="{w}" height="{h-2*p}" fill="{BORDER}"/>',
        # Bevel highlight (top/left) & shade (bottom/right)
        f'<rect x="{x+p}" y="{y+p}" width="{w-2*p}" height="{h-2*p}" fill="{LIGHT}"/>',
        f'<rect x="{x+2*p}" y="{y+2*p}" width="{w-3*p}" height="{h-3*p}" fill="{SHADE}"/>',
        # Main window interior
        f'<rect x="{x+2*p}" y="{y+2*p}" width="{w-4*p}" height="{h-4*p}" fill="{fill}"/>',
        # Top accent trim bar
        f'<rect x="{x+2*p}" y="{y+2*p}" width="{w-4*p}" height="{p}" fill="{accent}"/>',
        # Corner rivets
        f'<rect x="{x+3*p}" y="{y+4*p}" width="{p}" height="{p}" fill="{accent}"/>',
        f'<rect x="{x+w-4*p}" y="{y+4*p}" width="{p}" height="{p}" fill="{accent}"/>',
        f'<rect x="{x+3*p}" y="{y+h-4*p}" width="{p}" height="{p}" fill="{LIGHT}"/>',
        f'<rect x="{x+w-4*p}" y="{y+h-4*p}" width="{p}" height="{p}" fill="{LIGHT}"/>',
    ]
    return "".join(s)

def pixel_divider(x, y, w):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="{BORDER}"/>'
        f'<rect x="{x}" y="{y+2}" width="{w}" height="2" fill="{LIGHT}"/>'
    )

def wrap(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n{body}\n</svg>\n'
    )

# Pixel Art Sprites (12x12)
SPRITE_GLOBE = [
    "....CCCC....",
    "..CCGGGGCC..",
    ".CGGGGCCGGC.",
    ".CGGCCCCGGC.",
    "CCGGCCCCGGCC",
    "CCGGGGGGGGCC",
    "CCGGGGGGGGCC",
    "CCGGCCGGGGCC",
    ".CGGCCCGGGC.",
    ".CGGGGGGGGC.",
    "..CCGGGGCC..",
    "....CCCC....",
]

SPRITE_DOOM = [
    "...RRRRRR...",
    "..RRRRRRRR..",
    ".RRRRRRRRRR.",
    ".RRWWWRRWWR.",
    "RRRWGWRRWGWR",
    "RRRRRRRRRRRR",
    "RRRRRRRRRRRR",
    "RRWWWWWWWWRR",
    "RRW.W.W.W.RR",
    ".RRRRRRRRRR.",
    "..RR.RR.RR..",
    ".RR..RR..RR.",
]

SPRITE_REEL = [
    ".WWWWWWWWWW.",
    "WBBWWBBWWBBW",
    "WWWWWWWWWWWW",
    "CCCCCCCCCCCC",
    "C..........C",
    "C...GGGG...C",
    "C...GGGGG..C",
    "C...GGGG...C",
    "C..........C",
    "C..........C",
    "CCCCCCCCCCCC",
    "............",
]

SPRITE_HEART = [
    ".RR..RR.....",
    "RRRRRRRR....",
    "RWRRRRRR....",
    "RRRRRRRR....",
    ".RRRRRR.....",
    "..RRRR......",
    "...RR.......",
    "............",
    "GGGGGGGGGG..",
    "G..G..G..G..",
    "GGGGGGGGGG..",
    "............",
]

SPRITE_BOT = [
    ".....YY.....",
    ".....YY.....",
    "..CCCCCCCC..",
    ".CCCCCCCCCC.",
    ".CCWWCCWWCC.",
    ".CCBBCCBBCC.",
    ".CCCCCCCCCC.",
    ".CCRRRRRRCC.",
    "..CCCCCCCC..",
    "...CC..CC...",
    "..CCC..CCC..",
    "............",
]

SPRITE_ARCADE = [
    "..PPPPPPPP..",
    ".PPPPPPPPPP.",
    ".PPBBBBBBPP.",
    ".PPBGGGG BPP.".replace(" ",""),
    ".PPBGGGG BPP.".replace(" ",""),
    ".PPBBBBBBPP.",
    ".PPPPPPPPPP.",
    "PPPPYYRRPPPP",
    "PPPPPPPPPPPP",
    ".PPPPPPPPPP.",
    ".PPPPPPPPPP.",
    ".PPPP..PPPP.",
]

SPRITE_CHIP = [
    "..Y..Y..Y...",
    "..Y..Y..Y...",
    ".CCCCCCCCCC.",
    "YCCCCCCCCCCY",
    ".CCGGGGGGCC.",
    "YCCGGGGGGCCY",
    ".CCGGGGGGCC.",
    "YCCGGGGGGCCY",
    ".CCCCCCCCCC.",
    "..Y..Y..Y...",
    "..Y..Y..Y...",
    "............",
]

SPRITE_LAPTOP = [
    "..CCCCCCCC..",
    ".CBBBBBBBBBC",
    ".CBGGGGGGGBC",
    ".CBG....GGBC",
    ".CBGGGGGGGBC",
    ".CBBBBBBBBBC",
    "..CCCCCCCC..",
    "WWWWWWWWWWWW",
    "WYYYY..WWWW.",
    "WWWWWWWWWWWW",
    "............",
    "............",
]

SPRITE_GPU = [
    "GGGGGGGGGGGG",
    "GCCCCCCCCCCG",
    "GCBBBCBBBCBG",
    "GCBGBCBGBCBG",
    "GCBBBCBBBCBG",
    "GCCCCCCCCCCG",
    "GGGGGGGGGGGG",
    "..YY.YY.YY..",
    "............",
    "............",
    "............",
    "............",
]

PAL_BASE = {
    'R': RED, 'G': GREEN, 'B': "#11131c", 'C': CYAN,
    'W': CREAM, 'Y': GOLD, 'P': PURPLE
}

# ---------------- HERO ----------------
def hero():
    W, H = 1000, 324
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # Subtle pixel dither checkerboard background
    for y in range(0, H, 16):
        for x in range((y // 16 % 2) * 16, W, 32):
            b.append(f'<rect x="{x}" y="{y}" width="8" height="8" fill="#181a24"/>')

    b.append(rpg_box(8, 8, W - 20, H - 20, accent=GOLD, fill=PANEL))

    # Top Save Slot Status Bar
    b.append(px_text("SAVE FILE 01 // SHASHANK.SAV", 36, 30, scale=2, color=MUTED))
    # Blinking pixel heart + LVL badge
    b.append(f'<g><animate attributeName="opacity" values="1;0.2;1" dur="1.2s" calcMode="discrete" repeatCount="indefinite"/>')
    b.append(px_sprite(["RR.RR","RRRRR","RRRRR",".RRR.","..R.."], {'R': RED}, W - 245, 28, scale=3))
    b.append('</g>')
    b.append(px_text("LVL 03/04  CSE-AI&DS", W - 36, 30, scale=2, color=GREEN, align="right"))
    b.append(pixel_divider(32, 54, W - 68))

    # Big Pixel Title with Hard Block Shadow
    b.append(px_text("SHASHANK", 36, 72, scale=8, color=GOLD, shadow=BORDER))
    b.append(px_text("KONTIKAL", 36, 140, scale=8, color=CREAM, shadow=BORDER))

    # Blinking RPG Cursor Block next to name
    b.append(f'<rect x="530" y="140" width="24" height="56" fill="{GOLD}">'
             f'<animate attributeName="opacity" values="1;0" dur="0.8s" calcMode="discrete" repeatCount="indefinite"/></rect>')

    # Subtitle & Lore Hook
    b.append(px_text("> PHYSICS-INFORMED ML · RL AGENTS · HUMAN-IN-THE-LOOP AI", 36, 214, scale=2, color=CYAN))
    b.append(px_text("> BENGALURU, INDIA · WORLD-BUILDING & OBSESSIVE DETAIL", 36, 236, scale=2, color=MUTED))

    # Right-side 16-bit Minimap Radar Box
    mx, my, mw, mh = 710, 68, 250, 180
    b.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="{PANEL2}" stroke="{BORDER}" stroke-width="4"/>')
    for gx in range(mx + 25, mx + mw, 25):
        b.append(f'<rect x="{gx}" y="{my+4}" width="2" height="{mh-8}" fill="#222536"/>')
    for gy in range(my + 25, my + mh, 25):
        b.append(f'<rect x="{mx+4}" y="{gy}" width="{mw-8}" height="2" fill="#222536"/>')
    b.append(px_text("BLR SECTOR MAP", mx + mw // 2, my + 12, scale=2, color=GOLD, align="center"))
    # Pixel station nodes
    stations = [(745,115,GREEN),(790,145,GOLD),(845,105,CYAN),(890,165,RED),(815,190,GREEN),(925,125,GOLD),(760,185,CYAN)]
    for i, (sx, sy, sc) in enumerate(stations):
        b.append(f'<rect x="{sx}" y="{sy}" width="8" height="8" fill="{sc}">'
                 f'<animate attributeName="opacity" values="1;0.3;1" dur="1.6s" begin="{i*0.2}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    # Wind vector pixel arrows
    b.append(px_text("WIND 245 DEG", mx + mw // 2, my + mh - 24, scale=2, color=CYAN, align="center"))

    # Bottom 4 RPG Stat Chips
    chips = [
        ("-38.2%", "MAE DROP", GOLD),
        ("8.09MS", "CPU STEP", CYAN),
        ("32 REL", "SHIPPED", GREEN),
        ("42 STAR", "ATTENDMATE", RED),
    ]
    for i, (val, lbl, col) in enumerate(chips):
        cx = 36 + i * 234
        cy = 262
        b.append(f'<rect x="{cx}" y="{cy}" width="220" height="34" fill="{PANEL2}"/>')
        b.append(f'<rect x="{cx}" y="{cy}" width="6" height="34" fill="{col}"/>')
        b.append(px_text(val, cx + 16, cy + 10, scale=2, color=col))
        b.append(px_text(lbl, cx + 210, cy + 10, scale=2, color=MUTED, align="right"))

    return wrap(W, H, "".join(b))

# ---------------- QUEST CARD ----------------
def card(num, kind, title, lines, stat, sub, tags, color, sprite, w=490, h=236):
    b = [f'<rect width="{w}" height="{h}" fill="{BG}"/>']
    b.append(rpg_box(4, 4, w - 12, h - 12, accent=color, fill=PANEL))

    # Quest header & badge
    b.append(px_text(num, 26, 26, scale=2, color=MUTED))
    bw = len(kind) * 12 + 20
    bx = w - 28 - bw
    b.append(f'<rect x="{bx}" y="20" width="{bw}" height="24" fill="{PANEL2}"/>')
    b.append(f'<rect x="{bx}" y="20" width="4" height="24" fill="{color}"/>')
    b.append(px_text(kind, bx + bw // 2 + 2, 26, scale=2, color=color, align="center"))

    # Pixel Sprite Icon + Title
    b.append(f'<rect x="26" y="54" width="56" height="56" fill="{PANEL2}"/>')
    b.append(px_sprite(sprite, PAL_BASE, 30, 58, scale=4))
    b.append(px_text(title, 96, 66, scale=4, color=color, shadow=BORDER))

    # Description lines
    for i, line in enumerate(lines):
        b.append(px_text(line, 26, 122 + i * 18, scale=2, color=CREAM))

    # Bottom loot/metric bar
    yb = h - 54
    b.append(pixel_divider(24, yb, w - 52))
    b.append(px_text(stat, 26, h - 38, scale=2, color=color))
    b.append(px_text(sub, 26, h - 20, scale=2, color=MUTED))
    b.append(px_text(tags, w - 28, h - 28, scale=2, color=MUTED, align="right"))

    return wrap(w, h, "".join(b))

# ---------------- LOADOUT ----------------
def loadout():
    W, H = 1000, 268
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(rpg_box(6, 6, W - 16, H - 16, accent=CYAN, fill=PANEL))

    def node(x, tag, name, c, sprite, specs, role):
        s = [
            f'<rect x="{x}" y="24" width="430" height="216" fill="{PANEL2}"/>',
            f'<rect x="{x}" y="24" width="430" height="6" fill="{c}"/>',
            px_sprite(sprite, PAL_BASE, x + 16, 40, scale=3),
            px_text(tag, x + 64, 42, scale=2, color=c),
            px_text(name, x + 64, 62, scale=2, color=CREAM),
        ]
        # Blinking status LED
        s.append(f'<rect x="{x+404}" y="42" width="10" height="10" fill="{c}">'
                 f'<animate attributeName="opacity" values="1;0.2;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/></rect>')

        for i, (k, v, blocks) in enumerate(specs):
            y = 94 + i * 28
            s.append(px_text(k, x + 16, y + 3, scale=2, color=MUTED))
            s.append(px_text(v, x + 78, y + 3, scale=2, color=CREAM))
            # Segmented 10-block RPG stat bar
            for blk in range(10):
                bx = x + 260 + blk * 15
                fill_blk = c if blk < blocks else "#181a24"
                s.append(f'<rect x="{bx}" y="{y}" width="11" height="16" fill="{fill_blk}"/>')

        s.append(pixel_divider(x + 16, 182, 398))
        for i, line in enumerate(role):
            s.append(px_text(line, x + 16, 194 + i * 18, scale=2, color=c))
        return "".join(s)

    b.append(node(
        26, "SLOT 01 // FORGE", "MACBOOK PRO 14 M1 PRO", GOLD, SPRITE_LAPTOP,
        [("MEM", "32GB UNIFIED", 10), ("SSD", "512GB NVME", 4), ("GPU", "APPLE MPS", 6)],
        ["> PYTORCH MPS · FLUTTER / ANDROID", "> FASTAPI + NEXT.JS · UI CRAFT"]
    ))

    # Animated pixel data transfer packets between nodes
    for idx in range(3):
        py = 115 + idx * 16
        b.append(f'<rect x="466" y="{py}" width="12" height="6" fill="{GOLD if idx%2==0 else CYAN}">'
                 f'<animate attributeName="x" values="466;522;466" dur="{1.2+idx*0.3}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    b.append(px_text("SYNC", 500, 92, scale=2, color=MUTED, align="center"))

    b.append(node(
        544, "SLOT 02 // CUDA", "LEGION Y740 RTX 2070", CYAN, SPRITE_GPU,
        [("RAM", "32GB DDR4", 10), ("SSD", "2TB NVME", 10), ("VRAM", "8GB GDDR6", 7)],
        ["> CUDA TRAINING · RECURRENT PPO", "> CV MODELS · WIN/WSL + DOCKER"]
    ))

    return wrap(W, H, "".join(b))

# ---------------- FOOTER ----------------
def footer():
    W, H = 1000, 144
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(rpg_box(6, 6, W - 16, H - 16, accent=GOLD, fill=PANEL))

    # Blinking 16-bit Insert Coin / Press Start prompt
    b.append(f'<g><animate attributeName="opacity" values="1;0.15;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/>')
    b.append(px_text("PRESS START TO COLLABORATE", W // 2, 34, scale=4, color=GOLD, shadow=BORDER, align="center"))
    b.append('</g>')

    b.append(px_text("PLAYER 2 SLOT: OPEN · INTERNSHIPS · BUILDS · WEIRD IDEAS", W // 2, 78, scale=2, color=CREAM, align="center"))
    b.append(px_text("CHEAT CODE: TYPE IDKFA FOR ALL KEYS", W // 2, 104, scale=2, color=RED, align="center"))

    return wrap(W, H, "".join(b))

# Generate all assets
open("assets/hero.svg", "w").write(hero())
open("assets/loadout.svg", "w").write(loadout())
open("assets/footer.svg", "w").write(footer())

cards = [
    ("aerograph", "QUEST 01 · MAIN STORY", "SOLO", "AEROGRAPH",
     ["PHYSICS-INFORMED SPATIO-TEMPORAL GNN (WINDSTGNN) IN PURE PYTORCH.",
      "LIVE OPENAQ V3 + OPEN-METEO INGESTION, FASTAPI + MAPLIBRE 3D UI.",
      "OUTPERFORMS TEMPORAL BASELINES ACROSS 11 BENGALURU STATIONS."],
     "-38.2% MAE", "7.82 VS 12.65 UG/M3 · R2=0.879", "PYTORCH · FASTAPI · MAPLIBRE", GOLD, SPRITE_GLOBE, 980, 228),

    ("idkfa", "QUEST 02", "TEAM", "IDKFA",
     ["1.9M-PARAM EGOMAP-LANDMARK RECURRENT POLICY.",
      "CUSTOM TRUNCATED-BPTT PPO OVER 2.5M STEPS",
      "ON VIZDOOM WITH 16-SLOT LANDMARK MEMORY."],
     "8.09 MS/STEP", "SINGLE-THREAD CPU", "PYTORCH · RL · DOOM", CYAN, SPRITE_DOOM, 490, 236),

    ("splic", "QUEST 03", "TEAM", "SPLIC STUDIO",
     ["INDIC SHORT-FORM AUTO-EDITOR WITH SARVAM",
      "SAARAS V4 STT, SARVAM-105B CUTS, U2NET",
      "STICKERS & IN-BROWSER WEBCODECS EXPORT."],
     "WEBCODECS MP4", "IN-BROWSER RENDER", "NEXT.JS · SARVAM · ONNX", CYAN, SPRITE_REEL, 490, 236),

    ("attendmate", "QUEST 04", "DUO", "ATTENDMATE 2.0",
     ["OFFLINE-FIRST FLUTTER ATTENDANCE & BUNK",
      "ENGINE WITH 25M GEOFENCING, CALENDAR SYNC",
      "& SQLITE BACKUPS. CO-BUILT WITH A FRIEND."],
     "42 STARS · 32 REL", "SHIPPED ON GITHUB", "FLUTTER · SQLITE · MAPS", RED, SPRITE_HEART, 490, 236),

    ("kelsa", "QUEST 05", "SOLO", "KELSA.AI",
     ["SELF-HOSTED CAREER COPILOT FOR STUDENTS:",
      "TRACKS SKILLS, APPLICATIONS & RESUME",
      "CRITIQUES WITH ISOLATED LOCAL SESSIONS."],
     "SELF-HOSTED", "LOCAL-FIRST JSON", "FASTAPI · PYTHON", GREEN, SPRITE_BOT, 490, 236),

    ("whyfi", "QUEST 06", "SOLO", "WHY.FI",
     ["WEBCAM EMOTION-MIMIC ARCADE GAME: MATCH",
      "TARGET EXPRESSIONS LIVE VIA MEDIAPIPE",
      "OVER LOW-LATENCY FASTAPI WEBSOCKETS."],
     "REAL-TIME CV", "MEDIAPIPE SCORING", "FASTAPI · REACT · WS", GREEN, SPRITE_ARCADE, 490, 236),
]

for fn, num, kind, title, lines, stat, sub, tags, c, spr, w, h in cards:
    open(f"assets/q-{fn}.svg", "w").write(card(num, kind, title, lines, stat, sub, tags, c, spr, w, h))

open("assets/q-side.svg", "w").write(card(
    "SIDE QUESTS · BENCH", "CLASSIFIED", "SIGNAL + GLOVE",
    ["SIGN-LANGUAGE-GLOVE: MULTI-CHANNEL FLEX SENSORS + ML TRANSLATING ASL TO SPEECH.",
     "LORA-MESH-COMM: OFF-GRID PEER-TO-PEER PACKET ROUTING IN C FOR EDGE NODES."],
    "NOT OPEN-SOURCED", "BENCH PROTOTYPES · ASK FOR DEMO", "IOT · LORA · C", PURPLE, SPRITE_CHIP, 980, 206
))

print("Generated pixel-art SVGs in assets/")