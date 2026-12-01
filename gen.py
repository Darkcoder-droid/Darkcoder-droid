import os

os.makedirs("assets", exist_ok=True)

# Muted Monochrome + Tactical Game HUD Palette
BG      = "#0d0e12"   # Matte cartridge black
PANEL   = "#14161d"   # Card surface
PANEL2  = "#1a1d26"   # Recessed slot surface
BORDER  = "#07080b"   # Outer pixel outline
LINE    = "#292d3a"   # Subtle inner frame line
LINE_HI = "#383d4f"   # Highlight corner tick
DIM     = "#232734"   # Empty bar segment / grid
DARK    = "#4a5164"   # Sprite shadow shade
MUTED   = "#687085"   # Secondary metadata
SILVER  = "#a3aab8"   # Body copy & mid sprite
TEXT    = "#e5e7ec"   # Primary off-white text

# Restrained, desaturated accents
GOLD    = "#cfa35a"   # Warm brass (primary / main quest)
CYAN    = "#679fb3"   # Muted steel cyan (systems / RL)
SAGE    = "#689f7b"   # Muted sage (apps / live)
ROSE    = "#b86b6b"   # Muted terracotta (hardware / duo)
SLATE   = "#8a85b5"   # Muted slate-violet (bench / secret)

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


def text_width(text, scale=2):
    return len(text) * 6 * scale - scale if text else 0


def px_text(text, x, y, scale=2, color=TEXT, shadow=None, align="left"):
    text = text.upper()
    char_w = 6 * scale
    total_w = text_width(text, scale)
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
                        rects.append(
                            f'<rect x="{cx + c * scale}" y="{oy + r * scale}" '
                            f'width="{run * scale}" height="{scale}"/>'
                        )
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
                rects.append(
                    f'<rect x="{x + c * scale}" y="{y + r * scale}" '
                    f'width="{run * scale}" height="{scale}" fill="{palette[ch]}"/>'
                )
                c += run
            else:
                c += 1
    return "".join(rects)


def sprite_palette(accent):
    """Monochrome shades with one surgical accent color."""
    return {
        'W': TEXT,
        'S': SILVER,
        'D': DARK,
        'B': BG,
        'A': accent,
    }


def hud_frame(x, y, w, h, accent=GOLD, fill=PANEL):
    """Clean stepped 16-bit monochrome frame with subtle corner ticks."""
    p = 2
    s = [
        # Outer stepped ink border
        f'<rect x="{x + p}" y="{y}" width="{w - 2 * p}" height="{h}" fill="{BORDER}"/>',
        f'<rect x="{x}" y="{y + p}" width="{w}" height="{h - 2 * p}" fill="{BORDER}"/>',
        # Inner hairline border
        f'<rect x="{x + p}" y="{y + p}" width="{w - 2 * p}" height="{h - 2 * p}" fill="{LINE}"/>',
        # Main surface
        f'<rect x="{x + 2 * p}" y="{y + 2 * p}" width="{w - 4 * p}" height="{h - 4 * p}" fill="{fill}"/>',
        # Subtle top-left accent notch & corner ticks
        f'<rect x="{x + 2 * p}" y="{y + 2 * p}" width="32" height="{p}" fill="{accent}"/>',
        f'<rect x="{x + 2 * p}" y="{y + 2 * p}" width="{p}" height="12" fill="{accent}"/>',
        f'<rect x="{x + w - 2 * p - 6}" y="{y + 2 * p}" width="6" height="{p}" fill="{LINE_HI}"/>',
        f'<rect x="{x + 2 * p}" y="{y + h - 3 * p}" width="6" height="{p}" fill="{LINE_HI}"/>',
        f'<rect x="{x + w - 2 * p - 6}" y="{y + h - 3 * p}" width="6" height="{p}" fill="{LINE_HI}"/>',
    ]
    return "".join(s)


def hairline(x, y, w):
    return f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="{LINE}"/>'


def wrap(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n{body}\n</svg>\n'
    )


# Monochrome + Single-Accent Pixel Art Sprites (12x12)
# W=off-white, S=silver, D=dark slate, B=bg cutout, A=card accent

SPRITE_GLOBE = [
    "....SSSS....",
    "..SSDDDDSS..",
    ".SDDDAADDDS.",
    ".SDDAAAADDS.",
    "SSDDAAAADDSS",
    "SSDDDDDDDDSS",
    "SSDDWWDDDDSS",
    "SSDDWWWDDDSS",
    ".SDDWWDDDDS.",
    ".SDDDDDDDDS.",
    "..SSDDDDSS..",
    "....SSSS....",
]

SPRITE_DOOM = [
    "...SSSSSS...",
    "..SWWWWWWS..",
    ".SWWWWWWWWS.",
    ".SWBBBBBBWS.",
    "SSWBAAABAAWS",
    "SSWBBBBBBWSS",
    "SSWWWWWWWWSS",
    ".SWDDDDDDWS.",
    ".SWBWBWBWBS.",
    "..SWWWWWWS..",
    "...SS..SS...",
    "............",
]

SPRITE_REEL = [
    ".WWWWWWWWWW.",
    "WBBWWBBWWBBW",
    "SSSSSSSSSSSS",
    "DDDDDDDDDDDD",
    "D..........D",
    "D...AA.....D",
    "D...AAA....D",
    "D...AA.....D",
    "D..........D",
    "DDDDDDDDDDDD",
    "SSSSSSSSSSSS",
    "............",
]

SPRITE_HEART = [
    "............",
    "..SS....SS..",
    ".SWWS..SWWS.",
    ".SWWWSSWWWS.",
    ".SWWAAAAWWS.",
    ".SWWWWWWWWS.",
    "..SWWWWWWS..",
    "...SWWWWS...",
    "....SWWS....",
    ".....SS.....",
    "............",
    "............",
]

SPRITE_BOT = [
    ".....AA.....",
    ".....SS.....",
    "..SSSSSSSS..",
    ".SDDDDDDDDS.",
    ".SDWWDDWWDS.",
    ".SDWADDWADS.",
    ".SDDDDDDDDS.",
    ".SDSSSSSSDS.",
    "..SSSSSSSS..",
    "...DD..DD...",
    "..DDD..DDD..",
    "............",
]

SPRITE_ARCADE = [
    "..SSSSSSSS..",
    ".SDDDDDDDDS.",
    ".SDBBBBBBDS.",
    ".SDBAAAABDS.",
    ".SDBAAAABDS.",
    ".SDBBBBBBDS.",
    ".SSSSSSSSSS.",
    "SDDDAAWSDDDS",
    "SDDDDDDDDDDS",
    ".SDDDDDDDDS.",
    ".SDDD..DDDS.",
    "............",
]

SPRITE_CHIP = [
    "...S..S..S..",
    "..DDDDDDDD..",
    ".SDDDDDDDDS.",
    "SSDAAAAAAASS",
    ".SDAAWWAAADS",
    "SSDAAWWAAASS",
    ".SDAAAAAAADS",
    "SSDDDDDDDDSS",
    ".SDDDDDDDDS.",
    "..DDDDDDDD..",
    "...S..S..S..",
    "............",
]

SPRITE_LAPTOP = [
    "..SSSSSSSS..",
    ".SBBBBBBBBS.",
    ".SBDDDDDDBS.",
    ".SBDAAADDBS.",
    ".SBDDDDDDBS.",
    ".SBBBBBBBBS.",
    "..SSSSSSSS..",
    "WWWWWWWWWWWW",
    "WDDDD..DDDDW",
    "SSSSSSSSSSSS",
    "............",
    "............",
]

SPRITE_GPU = [
    "SSSSSSSSSSSS",
    "SDDDDDDDDDDS",
    "SDBBBSBBBSDS",
    "SDBABSDBABDS",
    "SDBBBSBBBSDS",
    "SDDDDDDDDDDS",
    "SSSSSSSSSSSS",
    "..AA.SS.SS..",
    "............",
    "............",
    "............",
    "............",
]

# Minimalist Cartridge Emblem for Hero (16x16)
SPRITE_CARTRIDGE = [
    "..SSSSSSSSSSSS..",
    ".SWWWWWWWWWWWWS.",
    ".SDDDDDDDDDDDDS.",
    ".SDDDDDDDDDDDDS.",
    ".SD.WWWWWWWW.DS.",
    ".SD.WAAAAAAW.DS.",
    ".SD.WWWWWWWW.DS.",
    ".SD.SSSSSSSS.DS.",
    ".SD.SSSSSSSS.DS.",
    ".SDDDDDDDDDDDDS.",
    ".SDDDDDDDDDDDDS.",
    ".SD..D..D..D.DS.",
    ".SD..D..D..D.DS.",
    "..SSSSSSSSSSSS..",
    "................",
    "................",
]


# Tech Stack Pixel Sprites (12x12)
SPRITE_PY = [
    "...SSSSSS...",
    "..SWWWWWWS..",
    "..SWBWWWWWS.",
    "..SSSSSSSS..",
    "SSSSDDDDDDDD",
    "SWWWDDDDAAAD",
    "SWWWDDDDAAAD",
    "SSSSDDDDAAAD",
    "....AAAAAAAA",
    "....AAAABAA.",
    "....AAAAAAA.",
    "............",
]

SPRITE_CPP = [
    "............",
    "..SSSS......",
    ".SWWWWS.....",
    ".SW.........",
    ".SW....A..A.",
    ".SW...AA.AAA",
    ".SW....A..A.",
    ".SWWWWS.....",
    "..SSSS......",
    "............",
    "............",
    "............",
]

SPRITE_TS = [
    ".SSSSSSSSSS.",
    "SWWWWWWWWWWS",
    "SWWWWWWWWWWS",
    "SWBBBBWWBBWS",
    "SWWBBWWBWWWS",
    "SWWBBWWBBWWS",
    "SWWBBWWWBBWS",
    "SWWBBWWBBWWS",
    "SWWWWWWWWWWS",
    "SWWAAAAAABWS",
    ".SSSSSSSSSS.",
    "............",
]

SPRITE_JS = [
    ".SSSSSSSSSS.",
    "SWWWWWWWWWWS",
    "SWWWWWWWWWWS",
    "SWWWBBWWBBWS",
    "SWWWBBWBWWWS",
    "SWWWBBWBBWWS",
    "SWBBBBWWBBWS",
    "SWWBBWWBBWWS",
    "SWWWWWWWWWWS",
    "SWWAAAAAABWS",
    ".SSSSSSSSSS.",
    "............",
]

SPRITE_HTML = [
    ".SSSSSSSSSS.",
    ".SWWWWWWWWS.",
    ".SWW.WW.WWS.",
    ".SW.W..W.WS.",
    ".S.W....W.S.",
    ".S.W....W.S.",
    ".SW.W..W.WS.",
    ".SWW.WW.WWS.",
    "..SWWWWWWS..",
    "...SSAAAS...",
    ".....SS.....",
    "............",
]

SPRITE_FLUTTER = [
    "......WWWW..",
    ".....WWWW...",
    "....WWWW....",
    "...WWWW.....",
    "..WWWW..AA..",
    ".WWWW..AAA..",
    "..WW..AAA...",
    ".....AAA....",
    "......AAA...",
    ".......AAA..",
    "........AA..",
    "............",
]

SPRITE_NODE = [
    ".....SS.....",
    "...SSWWSS...",
    ".SSWWWWWWSS.",
    ".SWDDDDDDWS.",
    ".SWDAAAADWS.",
    ".SWDAWWADWS.",
    ".SWDAAAADWS.",
    ".SWDDDDDDWS.",
    ".SSWWWWWWSS.",
    "...SSWWSS...",
    ".....SS.....",
    "............",
]

SPRITE_REACT = [
    "....S..S....",
    "..SS.WW.SS..",
    ".S..W..W..S.",
    ".S.W....W.S.",
    "..S..AA..S..",
    "..S..AA..S..",
    ".S.W....W.S.",
    ".S..W..W..S.",
    "..SS.WW.SS..",
    "....S..S....",
    "............",
    "............",
]

SPRITE_PYTORCH = [
    "......AA....",
    ".......AA...",
    "....SS......",
    "..SSWWSS....",
    ".SWW..WWS...",
    ".SW....WS...",
    ".SW....WS...",
    ".SWW..WWS...",
    "..SSWWSS....",
    "....SS......",
    "............",
    "............",
]

SPRITE_FASTAPI = [
    "...SSSSSS...",
    "..SWWWWWWS..",
    ".SWWWAAWWWS.",
    ".SWWAAAWWWS.",
    "SWWAAAAWWWWS",
    "SWWWAAWWWWWS",
    "SWWWWAAWWWWS",
    ".SWWAAAWWWS.",
    ".SWWAAWWWWS.",
    "..SWWWWWWS..",
    "...SSSSSS...",
    "............",
]

SPRITE_FIREBASE = [
    ".......AA...",
    "..SS..AAA...",
    ".SWW..AAAA..",
    ".SWWS.AAAA..",
    ".SWWWSAWWAS.",
    ".SWWWWAWWWS.",
    ".SWWWWWWWWS.",
    "..SWWWWWWS..",
    "...SWWWWS...",
    "....SSSS....",
    "............",
    "............",
]

SPRITE_DOCKER = [
    "....AA.AA...",
    "..AA.AA.AA..",
    "..SSSSSSSS..",
    ".SWWWWWWWWS.",
    "SWWBWWWWWWWS",
    "SWWWWWWWWWWS",
    "SWWWWWWWWWWS",
    ".SWWWWWWWWS.",
    "..SSSSSSSS..",
    "............",
    "............",
    "............",
]

SPRITE_GIT = [
    ".....AA.....",
    "....AAAA....",
    ".....AA.....",
    ".....WW.SS..",
    ".....WW.SS..",
    ".....WWWW...",
    ".....WW.....",
    ".....WW.....",
    "....AAAA....",
    ".....AA.....",
    "............",
    "............",
]

SPRITE_SQLITE = [
    "..SSSSSSSS..",
    ".SWWWWWWWWS.",
    "..SSSSSSSS..",
    ".SDDDDDDDDS.",
    ".SDWDDDDDDS.",
    "..SSSSSSSS..",
    ".SDDDDDDDDS.",
    ".SDADDDDDDS.",
    "..SSSSSSSS..",
    ".SDDDDDDDDS.",
    "..SSSSSSSS..",
    "............",
]

SPRITE_LINUX = [
    "SSSSSSSSSSSS",
    "SDDDDDDDDDDS",
    "SDW......DDS",
    "SD.W.....DDS",
    "SD..W....DDS",
    "SD.W.....DDS",
    "SDW..AAAADDS",
    "SDDDDDDDDDDS",
    "SSSSSSSSSSSS",
    "............",
    "............",
    "............",
]


# ---------------- MENU BUTTON ----------------
def menu_button(label, accent, w=156, h=34):
    b = [f'<rect width="{w}" height="{h}" fill="{BG}"/>']
    # Tactile 16-bit button frame with bottom bevel
    b.append(f'<rect x="2" y="0" width="{w - 4}" height="{h}" fill="{BORDER}"/>')
    b.append(f'<rect x="0" y="2" width="{w}" height="{h - 4}" fill="{BORDER}"/>')
    b.append(f'<rect x="2" y="2" width="{w - 4}" height="{h - 6}" fill="{LINE}"/>')
    b.append(f'<rect x="4" y="4" width="{w - 8}" height="{h - 10}" fill="{PANEL2}"/>')
    # Top highlight & left accent pip
    b.append(f'<rect x="4" y="4" width="{w - 8}" height="2" fill="{LINE_HI}"/>')
    b.append(f'<rect x="4" y="4" width="4" height="{h - 10}" fill="{accent}"/>')

    # Centered "> LABEL" text
    tw = text_width(label, scale=2)
    tx = (w - tw) // 2 + 8
    assert tx - 14 >= 10, f"Button label too wide: {label}"
    b.append(px_text(">", tx - 14, 10, scale=2, color=accent))
    b.append(px_text(label, tx, 10, scale=2, color=TEXT))

    return wrap(w, h, "".join(b))


# ---------------- HERO ----------------
def hero():
    W, H = 1000, 224
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(hud_frame(4, 4, W - 8, H - 8, accent=GOLD, fill=PANEL))

    # Top Save Slot Status Bar
    b.append(px_text("SAVE 01 // SHASHANK.SAV", 28, 22, scale=2, color=MUTED))
    status_lbl = "LVL 03 · BENGALURU"
    dot_x = W - 28 - text_width(status_lbl, scale=2) - 16
    b.append(f'<rect x="{dot_x}" y="25" width="8" height="8" fill="{SAGE}"/>')
    b.append(px_text(status_lbl, W - 28, 22, scale=2, color=SILVER, align="right"))
    b.append(hairline(28, 46, W - 56))

    # Big Crisp Monochrome Pixel Title
    b.append(px_text("SHASHANK", 28, 66, scale=7, color=TEXT, shadow=BORDER))
    b.append(px_text("KONTIKAL", 28, 124, scale=7, color=SILVER, shadow=BORDER))

    # Subtle Blinking Accent Cursor Block
    cursor_x = 28 + text_width("KONTIKAL", scale=7) + 14
    b.append(
        f'<rect x="{cursor_x}" y="124" width="18" height="49" fill="{GOLD}">'
        f'<animate attributeName="opacity" values="1;0" dur="0.9s" calcMode="discrete" repeatCount="indefinite"/>'
        f'</rect>'
    )

    # Clean One-Line Tagline
    b.append(px_text(">", 28, 184, scale=2, color=GOLD))
    b.append(px_text("PHYSICS-INFORMED ML · RL AGENTS · HUMAN-IN-THE-LOOP AI", 48, 184, scale=2, color=SILVER))

    # Minimalist Right Cartridge Emblem (balances hero without radar clutter)
    ex, ey = W - 148, 66
    b.append(f'<rect x="{ex}" y="{ey}" width="116" height="116" fill="{PANEL2}"/>')
    b.append(f'<rect x="{ex}" y="{ey}" width="116" height="2" fill="{LINE}"/>')
    b.append(f'<rect x="{ex}" y="{ey + 114}" width="116" height="2" fill="{LINE}"/>')
    b.append(px_sprite(SPRITE_CARTRIDGE, sprite_palette(GOLD), ex + 18, ey + 14, scale=5))
    b.append(px_text("SLOT 01", ex + 58, ey + 94, scale=2, color=MUTED, align="center"))

    return wrap(W, H, "".join(b))


# ---------------- QUEST CARD (UNIFORM FULL-WIDTH ROW) ----------------
def card(num, kind, title, line, stat, tags, accent, sprite, w=980, h=136):
    b = [f'<rect width="{w}" height="{h}" fill="{BG}"/>']
    b.append(hud_frame(2, 2, w - 4, h - 4, accent=accent, fill=PANEL))

    # Left Monochrome Pixel Icon Slot
    b.append(f'<rect x="22" y="22" width="56" height="56" fill="{PANEL2}"/>')
    b.append(f'<rect x="22" y="22" width="56" height="2" fill="{LINE}"/>')
    b.append(px_sprite(sprite, sprite_palette(accent), 26, 26, scale=4))

    # Header Row: Quest Number & Clean Monochrome Tag with Accent Pip
    b.append(px_text(num, 96, 20, scale=2, color=MUTED))
    bw = text_width(kind, scale=2) + 26
    bx = w - 22 - bw
    b.append(f'<rect x="{bx}" y="16" width="{bw}" height="22" fill="{PANEL2}"/>')
    b.append(f'<rect x="{bx}" y="16" width="3" height="22" fill="{accent}"/>')
    b.append(px_text(kind, bx + 13, 20, scale=2, color=SILVER))

    # Crisp Off-White Title
    b.append(px_text(title, 96, 44, scale=4, color=TEXT, shadow=BORDER))

    # Single-Line Description (verified to fit cleanly)
    max_text_w = w - 96 - 24
    assert text_width(line, scale=2) <= max_text_w, f"Line overflow in {title}: {line}"
    b.append(px_text(line, 96, 80, scale=2, color=SILVER))

    # Clean Single-Row Footer (Stat Left, Tags Right)
    yb = h - 34
    b.append(hairline(22, yb, w - 44))
    b.append(f'<rect x="22" y="{h - 22}" width="4" height="10" fill="{accent}"/>')
    b.append(px_text(stat, 32, h - 24, scale=2, color=TEXT))
    b.append(px_text(tags, w - 22, h - 24, scale=2, color=MUTED, align="right"))

    return wrap(w, h, "".join(b))


# ---------------- LOADOUT ----------------
def loadout():
    W, H = 1000, 224
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(hud_frame(4, 4, W - 8, H - 8, accent=CYAN, fill=PANEL))

    def node(x, tag, name, accent, sprite, specs, role):
        nw = 456
        s = [
            f'<rect x="{x}" y="20" width="{nw}" height="184" fill="{PANEL2}"/>',
            f'<rect x="{x}" y="20" width="{nw}" height="2" fill="{LINE}"/>',
            f'<rect x="{x}" y="20" width="32" height="2" fill="{accent}"/>',
            px_sprite(sprite, sprite_palette(accent), x + 16, 34, scale=3),
            px_text(tag, x + 64, 34, scale=2, color=accent),
            px_text(name, x + 64, 54, scale=2, color=TEXT),
        ]

        for i, (k, v, blocks) in enumerate(specs):
            y = 84 + i * 24
            s.append(px_text(k, x + 16, y + 2, scale=2, color=MUTED))
            s.append(px_text(v, x + 76, y + 2, scale=2, color=SILVER))
            # Clean Monochrome Segmented Bar with Accent Tip
            for blk in range(10):
                bx = x + 266 + blk * 17
                if blk < blocks:
                    fill_blk = accent if blk == blocks - 1 else SILVER
                else:
                    fill_blk = DIM
                s.append(f'<rect x="{bx}" y="{y + 2}" width="12" height="12" fill="{fill_blk}"/>')

        s.append(hairline(x + 16, 160, nw - 32))
        assert text_width(role, scale=2) <= nw - 32, f"Role overflow in {name}: {role}"
        s.append(px_text(role, x + 16, 174, scale=2, color=MUTED))
        return "".join(s)

    b.append(node(
        24, "NODE 01 // FORGE", "MACBOOK PRO 14 M1 PRO", GOLD, SPRITE_LAPTOP,
        [("MEM", "32GB UNIFIED", 10), ("SSD", "512GB NVME", 4), ("GPU", "APPLE MPS", 6)],
        "PYTORCH MPS · FLUTTER · NEXT.JS"
    ))

    # Static Clean Link Indicator Between Nodes
    b.append(px_text("<>", 500, 105, scale=2, color=MUTED, align="center"))

    b.append(node(
        520, "NODE 02 // CUDA", "LEGION Y740 RTX 2070", CYAN, SPRITE_GPU,
        [("RAM", "32GB DDR4", 10), ("SSD", "2TB NVME", 10), ("VRAM", "8GB GDDR6", 7)],
        "CUDA · RECURRENT PPO · WSL/DOCKER"
    ))

    return wrap(W, H, "".join(b))


# ---------------- TECH STACK ----------------
def stack():
    W, H = 1000, 312
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(hud_frame(4, 4, W - 8, H - 8, accent=GOLD, fill=PANEL))

    groups = [
        ("LANGUAGES", GOLD, [
            ("PYTHON", SPRITE_PY),
            ("C / C++", SPRITE_CPP),
            ("TYPESCRIPT", SPRITE_TS),
            ("JAVASCRIPT", SPRITE_JS),
            ("HTML", SPRITE_HTML),
        ]),
        ("APP & ML", CYAN, [
            ("FLUTTER", SPRITE_FLUTTER),
            ("NODE.JS", SPRITE_NODE),
            ("REACT/NEXT", SPRITE_REACT),
            ("PYTORCH", SPRITE_PYTORCH),
            ("FASTAPI", SPRITE_FASTAPI),
        ]),
        ("DATA & OPS", SAGE, [
            ("FIREBASE", SPRITE_FIREBASE),
            ("DOCKER", SPRITE_DOCKER),
            ("GIT", SPRITE_GIT),
            ("SQLITE", SPRITE_SQLITE),
            ("LINUX/WSL", SPRITE_LINUX),
        ]),
    ]

    tile_w = 180
    tile_h = 58
    gap = 12
    for row_idx, (cat, accent, items) in enumerate(groups):
        ry = 20 + row_idx * 94
        # Category header + hairline
        b.append(f'<rect x="26" y="{ry + 2}" width="6" height="10" fill="{accent}"/>')
        b.append(px_text(cat, 40, ry, scale=2, color=MUTED))
        hdr_end = 40 + text_width(cat, scale=2) + 12
        b.append(hairline(hdr_end, ry + 6, W - 26 - hdr_end))

        # 5 Uniform Pixelated Tech Tiles
        ty = ry + 22
        for col_idx, (label, spr) in enumerate(items):
            tx = 26 + col_idx * (tile_w + gap)
            b.append(f'<rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" fill="{PANEL2}"/>')
            b.append(f'<rect x="{tx}" y="{ty}" width="{tile_w}" height="2" fill="{LINE}"/>')
            b.append(f'<rect x="{tx}" y="{ty}" width="3" height="{tile_h}" fill="{accent}"/>')
            b.append(px_sprite(spr, sprite_palette(accent), tx + 11, ty + 11, scale=3))
            assert text_width(label, scale=2) <= tile_w - 58, f"Stack label overflow: {label}"
            b.append(px_text(label, tx + 54, ty + 22, scale=2, color=TEXT))

    return wrap(W, H, "".join(b))


# ---------------- FOOTER ----------------
def footer():
    W, H = 1000, 104
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    b.append(hud_frame(4, 4, W - 8, H - 8, accent=GOLD, fill=PANEL))

    title = "PRESS START TO COLLABORATE"
    tw = text_width(title, scale=3)
    tx = (W - tw) // 2 + 12

    # Gentle Blinking Cursor Triangle Only (headline stays solid & readable)
    b.append(
        f'<g><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/>'
        + px_text(">", tx - 26, 26, scale=3, color=GOLD)
        + '</g>'
    )
    b.append(px_text(title, tx, 26, scale=3, color=TEXT, shadow=BORDER))
    b.append(px_text("PLAYER 2 SLOT: OPEN · INTERNSHIPS · BUILDS · WEIRD IDEAS", W // 2, 64, scale=2, color=MUTED, align="center"))

    return wrap(W, H, "".join(b))


# Generate all assets
with open("assets/hero.svg", "w") as f:
    f.write(hero())
with open("assets/loadout.svg", "w") as f:
    f.write(loadout())
with open("assets/stack.svg", "w") as f:
    f.write(stack())
with open("assets/footer.svg", "w") as f:
    f.write(footer())

cards = [
    ("aerograph", "QUEST 01 · MAIN STORY", "SOLO", "AEROGRAPH",
     "PHYSICS-INFORMED SPATIO-TEMPORAL GNN (WINDSTGNN) + MAPLIBRE 3D UI.",
     "-38.2% MAE · R2=0.879", "PYTORCH · FASTAPI · MAPLIBRE", GOLD, SPRITE_GLOBE),

    ("idkfa", "QUEST 02", "TEAM", "IDKFA",
     "1.9M-PARAM EGOMAP RECURRENT PPO AGENT ON VIZDOOM (16-SLOT MEMORY).",
     "8.09 MS/STEP · CPU", "PYTORCH · RL · DOOM", CYAN, SPRITE_DOOM),

    ("splic", "QUEST 03", "TEAM", "SPLIC STUDIO",
     "INDIC SHORT-FORM AUTO-EDITOR: SARVAM STT, U2NET & WEBCODECS MP4.",
     "IN-BROWSER RENDER", "NEXT.JS · SARVAM · ONNX", CYAN, SPRITE_REEL),

    ("attendmate", "QUEST 04", "DUO", "ATTENDMATE 2.0",
     "OFFLINE-FIRST FLUTTER ATTENDANCE ENGINE WITH 25M GEOFENCING & SQLITE.",
     "42 STARS · 32 REL", "FLUTTER · SQLITE · MAPS", ROSE, SPRITE_HEART),

    ("kelsa", "QUEST 05", "SOLO", "KELSA.AI",
     "SELF-HOSTED CAREER COPILOT TRACKING SKILLS, APPS & RESUME CRITIQUES.",
     "LOCAL-FIRST JSON", "FASTAPI · PYTHON", SAGE, SPRITE_BOT),

    ("whyfi", "QUEST 06", "SOLO", "WHY.FI",
     "WEBCAM EMOTION-MIMIC ARCADE GAME USING MEDIAPIPE OVER WEBSOCKETS.",
     "REAL-TIME CV", "FASTAPI · REACT · WS", SAGE, SPRITE_ARCADE),

    ("side", "SIDE QUESTS · BENCH", "CLASSIFIED", "SIGNAL + GLOVE",
     "SIGN-LANGUAGE FLEX GLOVE + OFF-GRID C LORA MESH (BENCH PROTOTYPES).",
     "NOT OPEN-SOURCED", "IOT · LORA · C", SLATE, SPRITE_CHIP),
]

for fn, num, kind, title, line, stat, tags, c, spr in cards:
    with open(f"assets/q-{fn}.svg", "w") as f:
        f.write(card(num, kind, title, line, stat, tags, c, spr))

buttons = [
    ("github", "GITHUB", SILVER),
    ("portfolio", "PORTFOLIO", GOLD),
    ("linkedin", "LINKEDIN", CYAN),
    ("instagram", "INSTAGRAM", ROSE),
    ("email", "EMAIL", SAGE),
]

for fn, label, accent in buttons:
    with open(f"assets/btn-{fn}.svg", "w") as f:
        f.write(menu_button(label, accent))

print("Generated muted monochrome pixel-art SVGs in assets/")
