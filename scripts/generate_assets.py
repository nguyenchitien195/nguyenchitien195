"""Lofi Night Indigo Pixel README assets -> ../assets  (run: python3 scripts/generate_assets.py)"""
import base64, os, random, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
os.makedirs(OUT, exist_ok=True)
BG, IND, IND3, SKY, GOLD, PINK, GREEN = "#0F1432", "#312E81", "#6366F1", "#93C5FD", "#FBBF24", "#F9A8D4", "#4ADE80"
SANS = "'Inter','Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'SF Mono','Menlo','Consolas','Courier New',monospace"

CSS = f"""
.tw{{animation:tw 3s ease-in-out infinite}}@keyframes tw{{0%,100%{{opacity:.1}}50%{{opacity:1}}}}
.bl{{animation:bl 1s steps(1) infinite}}@keyframes bl{{50%{{opacity:0}}}}
.pulse{{animation:pulse 4s ease-in-out infinite}}@keyframes pulse{{0%,100%{{opacity:.25}}50%{{opacity:.85}}}}
.flick{{animation:flick 2.4s steps(1) infinite}}@keyframes flick{{0%{{opacity:.9}}20%{{opacity:.5}}30%{{opacity:1}}55%{{opacity:.6}}75%{{opacity:1}}}}
.steam{{animation:steam 3.6s steps(9) infinite;opacity:0}}
@keyframes steam{{0%{{transform:translate(0,0);opacity:0}}15%{{opacity:.85}}50%{{transform:translate(3px,-14px)}}75%{{transform:translate(-2px,-24px)}}100%{{transform:translate(2px,-36px);opacity:0}}}}
.dust{{animation:dust 9s linear infinite;opacity:0}}
@keyframes dust{{0%{{transform:translate(0,0);opacity:0}}20%{{opacity:.9}}80%{{opacity:.7}}100%{{transform:translate(14px,-60px);opacity:0}}}}
.wave{{transform-box:fill-box;transform-origin:70% 80%;animation:wave 1.6s ease-in-out infinite}}
@keyframes wave{{0%,60%,100%{{transform:rotate(0)}}10%,30%,50%{{transform:rotate(18deg)}}20%,40%{{transform:rotate(-10deg)}}}}
.drift{{animation:drift 6s steps(6) infinite}}@keyframes drift{{50%{{transform:translateY(-4px)}}}}
"""

def svg(w, h, body, defs="", extra_css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>{CSS}{extra_css}</style><defs>{defs}</defs>{body}</svg>')

def write(name, s):
    open(os.path.join(OUT, name), "w").write(s)

_id = [0]
def typed(x, y, text, start, per, T, size, fill, width, weight=700, family=SANS, cursor=None):
    """typing effect on proportional text: width is the final text width (textLength)."""
    _id[0] += 1
    cid = f"cp{_id[0]}"
    n = len(text.replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<"))
    kt, vals = [0.0], [0.0]
    for k in range(1, n + 1):
        kt.append((start + k * per) / T); vals.append(round(width * k / n, 1))
    kt += [0.97, 1.0]; vals += [0.0, 0.0]
    kts = ";".join(f"{t:.4f}" for t in kt)
    clip = (f'<clipPath id="{cid}"><rect x="{x-2}" y="{y-size*1.1}" height="{size*1.5}" width="0">'
            f'<animate attributeName="width" calcMode="discrete" dur="{T}s" repeatCount="indefinite" keyTimes="{kts}" values="{";".join(map(str, vals))}"/></rect></clipPath>')
    t = (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" font-family="{family}" fill="{fill}" '
         f'textLength="{width}" lengthAdjust="spacingAndGlyphs" clip-path="url(#{cid})" xml:space="preserve">{text}</text>')
    return clip + t

def img64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

# ======================= HERO =======================
W, H = 1800, 446
def code_screen(x, y, w, h, bg, seed, speed):
    """scrolling fake code lines inside a screen"""
    random.seed(seed)
    pal = ["#4ADE80", "#93C5FD", "#F472B6", "#FBBF24", "#C4B5FD", "#67E8F9"]
    rows = int(h / 6) + 2
    lines = ""
    for r in range(rows):
        ind = random.choice([0, 0, 6, 12, 12, 18]); xx = ind
        if random.random() < .18: continue
        for _ in range(random.randint(1, 3)):
            lw = random.choice([8, 12, 16, 22, 28]); lw = min(lw, w - 6 - xx)
            if lw <= 2: break
            lines += f'<rect x="{xx}" y="{r*6}" width="{lw}" height="2" fill="{random.choice(pal)}"/>'
            xx += lw + 3
    period = rows * 6
    cid = f"scr{seed}"
    css = f"@keyframes sc{seed}{{to{{transform:translateY(-{period}px)}}}}.s{seed}{{animation:sc{seed} {speed}s steps({rows}) infinite}}"
    body = (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
            f'<g clip-path="url(#{cid})"><g transform="translate({x+3},{y+3})"><g class="s{seed}">{lines}<g transform="translate(0,{period})">{lines}</g></g></g></g>'
            f'<rect class="bl" x="{x+3}" y="{y+h-6}" width="3" height="3" fill="{GOLD}"/>')
    return body, css

def glow(cx, cy, rx, ry, color, cls="pulse", delay=0, blur=8):
    return (f'<ellipse class="{cls}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{color}" filter="url(#b{blur})" '
            f'style="animation-delay:{delay}s;mix-blend-mode:screen"/>')

hero_defs = "".join(f'<filter id="b{b}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{b}"/></filter>' for b in (3, 6, 8, 14))
hero_defs += (f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset=".05" stop-color="{BG}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
              '<linearGradient id="ttl" x1="0" x2="1"><stop offset="0" stop-color="#A5B4FC"/><stop offset="1" stop-color="#D8B4FE"/></linearGradient>')

b = f'<image width="{W}" height="{H}" href="{img64(os.path.join(HERE, "src", "hero_base.jpg"), "image/jpeg")}"/>'
# hide the baked-in text/icons: fade into flat panel colour, extend sparkle area
css = ""
# --- light atmosphere
b += glow(1000, 112, 110, 7, "#A855F7", delay=0)          # purple shelf LED
b += glow(75, 126, 85, 6, "#38BDF8", delay=1.2)           # cyan shelf LED
b += glow(735, 78, 38, 38, "#FEF3C7", delay=2, blur=14)   # moon halo
b += glow(1085, 345, 24, 40, "#F472B6", cls="flick", blur=8)  # RGB PC tower
b += glow(1085, 372, 18, 18, "#22D3EE", cls="flick", delay=1.1, blur=6)
# --- code running on screens
for (x, y, w, h, bgc, seed, sp) in [(98, 160, 82, 96, "#2A375A", 1, 6), (822, 170, 92, 88, "#253356", 2, 7)]:
    body, c = code_screen(x, y, w, h, bgc, seed, sp); b += body; css += c
# digital counter 00:00 -> 99:99 (+1 every second, independent per-digit periods = ~3KB)
SEG = {"0":"abcdef","1":"bc","2":"abdeg","3":"abcdg","4":"bcfg","5":"acdfg","6":"acdefg","7":"abc","8":"abcdefg","9":"abcfg"}
def seg_rects(x, y):  # 7px wide, 14px tall digit
    return {"a":(x+1,y,5,2),"b":(x+5,y+1,2,6),"c":(x+5,y+7,2,6),"d":(x+1,y+12,5,2),"e":(x,y+7,2,6),"f":(x,y+1,2,6),"g":(x+1,y+6,5,2)}
def counter_clock():
    o = '<rect x="853" y="285" width="46" height="22" fill="#0C2431"/>'
    for dx, dur in [(856, 10000), (865, 1000), (881, 100), (890, 10)]:
        for sname, (rx_, ry_, rw_, rh_) in seg_rects(dx, 289).items():
            times, vals, prev = [], [], None
            for d in range(10):
                v = 1 if sname in SEG[str(d)] else 0
                if v != prev: times.append(d / 10); vals.append(v); prev = v
            o += (f'<rect x="{rx_}" y="{ry_}" width="{rw_}" height="{rh_}" fill="#67E8F9" opacity="{vals[0]}">'
                  f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{";".join(f"{t:.1f}" for t in times)}" values="{";".join(map(str, vals))}"/></rect>')
    o += '<g class="bl"><rect x="876" y="292" width="2" height="2" fill="#67E8F9"/><rect x="876" y="299" width="2" height="2" fill="#67E8F9"/></g>'
    return o
b += counter_clock()
# --- steaming coffee
for i, (dx, d) in enumerate([(0, 0), (6, 1.2), (-5, 2.4)]):
    b += f'<g class="steam" style="animation-delay:{d}s"><rect x="{289+dx}" y="372" width="5" height="5" fill="#E2E8F0"/><rect x="{293+dx}" y="368" width="4" height="4" fill="#CBD5E1"/></g>'
# --- twinkling stars in window + dust motes
for (sx, sy) in [(288, 64), (564, 57), (380, 30), (700, 40), (330, 150), (610, 120)]:
    b += f'<g class="tw" style="animation-delay:{(sx%7)/3:.1f}s"><rect x="{sx-1}" y="{sy-5}" width="3" height="11" fill="#fff"/><rect x="{sx-5}" y="{sy-1}" width="11" height="3" fill="#fff"/></g>'
random.seed(3)
for i in range(26):
    x, y = random.randrange(1200, 1780, 4), random.randrange(14, 430, 4)
    b += f'<rect class="tw" x="{x}" y="{y}" width="{random.choice([2,3,4])}" height="{random.choice([2,3,4])}" fill="{random.choice(["#fff", SKY, "#C4B5FD", GOLD])}" style="animation-delay:{random.random()*3:.1f}s"/>'
# --- typed text (right panel), centred at x=1490
T = 14
def cx(wd): return 1490 - wd / 2
b += typed(cx(330), 150, "Hi there!", 0.3, 0.14, T, 66, "url(#ttl)", 330, 800)
b += f'<g class="wave"><text x="{cx(330)+352}" y="150" font-size="58">👋</text></g>'
b += typed(cx(372), 222, "I'm a Developer", 2.4, 0.12, T, 46, "#E8EAF6", 372, 700)
b += typed(cx(430), 282, "Code · Build · Explore · Repeat", 4.9, 0.08, T, 24, "#F1F5F9", 430, 500)
b += f'<rect class="bl" x="{cx(430)+436}" y="262" width="12" height="24" fill="{GOLD}"/>'
b += f'<text x="1490" y="340" text-anchor="middle" font-size="15" font-family="{MONO}" fill="#6366F1" class="pulse">&gt; lofi.play() ♪</text>'
write("hero.svg", svg(W, H, b, hero_defs, css))

# ======================= SECTION TITLES =======================
def title(name, text, color=SKY, w=880):
    tw = len(text) * 17
    s = f'<rect width="{w}" height="80" fill="{BG}"/><g transform="translate(0,22)">'
    s += f'<rect x="16" y="12" width="8" height="28" fill="{color}"/><rect x="24" y="12" width="4" height="28" fill="{IND3}"/>'
    s += typed(42, 36, text, 0.2, 0.1, 8, 26, color, tw, 800, MONO)
    s += f'<rect class="bl" x="{42+tw+6}" y="14" width="12" height="24" fill="{GOLD}"/>'
    s += f'<rect x="{42+tw+30}" y="25" width="{w-(42+tw+30)-24}" height="2" fill="{IND3}" opacity=".6"/>'
    s += f'<rect x="{w-24}" y="12" width="8" height="8" fill="{GOLD}"/><rect x="{w-32}" y="12" width="4" height="4" fill="{PINK}"/></g>'
    write(f"title_{name}.svg", svg(w, 80, s))

title("about", "./about-me"); title("stack", "tech-stack --list"); title("stats", "git log --stats", PINK)
title("projects", "ls ~/projects", GREEN); title("contact", "ping --me", GOLD)

# ======================= TERMINAL (about) =======================
W2, H2 = 880, 300
s = f'<rect width="{W2}" height="{H2}" fill="{BG}"/>'
s += f'<rect x="2" y="2" width="{W2-4}" height="{H2-4}" fill="none" stroke="{IND3}" stroke-width="4"/>'
s += f'<rect x="6" y="6" width="{W2-12}" height="34" fill="{IND}"/>'
for i, c in enumerate(["#F87171", GOLD, GREEN]):
    s += f'<rect x="{20+i*24}" y="16" width="12" height="12" fill="{c}"/>'
s += f'<text x="{W2/2}" y="29" text-anchor="middle" font-size="14" font-family="{MONO}" font-weight="700" fill="{SKY}">tien@dev: ~/about-me</text>'
T = 12
rows = [("tien@dev:~$ ./about-me", GREEN, .2), ("&gt; Passionate Developer", "#E0E7FF", 2.0), ("&gt; Love Clean Code &amp; Great UX", "#E0E7FF", 3.6),
        ("&gt; Always Learning", "#E0E7FF", 5.6), ("&gt; Dream Big", "#E0E7FF", 6.9)]
for i, (t, c, st) in enumerate(rows):
    n = len(t.replace("&amp;", "&").replace("&gt;", ">"))
    s += typed(30, 88 + i * 38, t, st, .07, T, 20, c, n * 12, 700, MONO)
s += f'<rect class="bl" x="30" y="{88+5*38-18}" width="12" height="22" fill="{GOLD}"/>'
# scrolling mini-code panel on the right
body, c = code_screen(600, 60, 250, 210, "#141A3F", 9, 9)
s += body + f'<rect x="600" y="60" width="250" height="210" fill="none" stroke="{IND}" stroke-width="3"/>'
s += f'<text x="725" y="256" text-anchor="middle" font-size="11" font-family="{MONO}" fill="{GOLD}" class="pulse">Keep coding… ✨</text>'
write("about.svg", svg(W2, H2, s, "", c))

# ======================= FOOTER =======================
W3, H3 = 880, 120
random.seed(11)
s = f'<rect width="{W3}" height="{H3}" fill="{BG}"/>'
for i in range(40):
    s += f'<rect class="tw" x="{random.randrange(8,W3-8,4)}" y="{random.randrange(6,70,4)}" width="3" height="3" fill="{random.choice(["#fff", SKY, GOLD, PINK])}" style="animation-delay:{random.random()*3:.1f}s"/>'
x = 0
for layer, col, hmax in [(0, "#1A1C4B", 70), (1, "#12163A", 46)]:
    x = -random.randrange(0, 30)
    while x < W3:
        bw = random.choice([28, 36, 44, 56]); bh = random.randrange(16, hmax, 4)
        s += f'<rect x="{x}" y="{H3-bh}" width="{bw}" height="{bh}" fill="{col}"/>'
        for wy in range(H3 - bh + 6, H3 - 4, 10):
            for wx in range(x + 5, x + bw - 6, 9):
                if random.random() < .35:
                    s += f'<rect class="tw" x="{wx}" y="{wy}" width="4" height="5" fill="{random.choice([GOLD, SKY, PINK])}" style="animation-delay:{random.random()*4:.1f}s"/>'
        x += bw + random.choice([0, 4])
s += f'<text x="{W3/2}" y="40" text-anchor="middle" font-size="16" font-family="{MONO}" font-weight="700" fill="#E0E7FF">Thanks for visiting · Keep coding…</text>'
write("footer.svg", svg(W3, H3, s))

# ======================= TECH GROUP HEADERS =======================
def group(name, text, color):
    w = 290
    s = f'<rect width="{w}" height="44" fill="{BG}"/><rect x="0" y="0" width="{w}" height="44" fill="none" stroke="{IND}" stroke-width="3"/>'
    s += f'<rect x="3" y="3" width="8" height="38" fill="{color}"/>'
    s += typed(26, 29, text, 0.2, 0.08, 7, 18, color, len(text) * 11, 800, MONO)
    s += f'<rect class="bl" x="{26+len(text)*11+6}" y="12" width="9" height="20" fill="{GOLD}"/>'
    write(f"group_{name}.svg", svg(w, 44, s))
group("frontend", "FRONTEND", SKY); group("backend", "BACKEND", PINK); group("tools", "DEVOPS &amp; TOOLS", GREEN)

# ======================= INFO CARD =======================
W4, H4 = 540, 300
s = f'<rect width="{W4}" height="{H4}" fill="{BG}"/><rect x="2" y="2" width="{W4-4}" height="{H4-4}" fill="none" stroke="{IND3}" stroke-width="4"/>'
s += f'<rect x="6" y="6" width="{W4-12}" height="34" fill="{IND}"/><text x="20" y="29" font-size="14" font-family="{MONO}" font-weight="700" fill="{SKY}">profile.yml</text>'
for i, (k, v, c) in enumerate([("location", "Vietnam (UTC+7)", SKY), ("role", "Full-Stack Developer", "#C4B5FD"), ("focus", "Web apps &amp; Cloud edge", PINK),
                               ("fuel", "Lofi beats + coffee", GOLD), ("learning", "System design", GREEN), ("ask_me", "React · Node · TS", SKY)]):
    y = 82 + i * 34
    s += f'<rect x="22" y="{y-12}" width="8" height="8" fill="{c}"/><text x="42" y="{y}" font-size="16" font-family="{MONO}" font-weight="700" fill="#94A3B8">{k}:</text>'
    s += f'<text x="160" y="{y}" font-size="16" font-family="{MONO}" font-weight="700" fill="#E0E7FF">{v}</text>'
s += f'<rect class="bl" x="22" y="{82+6*34-10}" width="10" height="16" fill="{GOLD}"/>'
write("info.svg", svg(W4, H4, s))

# ======================= COMBINED ABOUT PANEL (no white table gutters) =======================
def inner(name):
    t = open(os.path.join(OUT, name)).read()
    css = t[t.index("<style>")+7:t.index("</style>")]
    dfs = t[t.index("<defs>")+6:t.index("</defs>")]
    body = t[t.index("</defs>")+7:-6]
    return css, dfs, body
ca, da, ba = inner("about.svg"); ci, di, bi = inner("info.svg")
# the two bodies reference clip ids from the same counter -> already unique
write("about_all.svg", svg(1440, 300, f'<rect width="1440" height="300" fill="{BG}"/><g>{ba}</g><g transform="translate(900,0)">{bi}</g>', da + di, ""))

# ======================= BUTTONS (28px, dark, adjacent = one strip) =======================
def btn(name, text, color):
    w = 26 + len(text) * 10 + 14
    s = (f'<rect width="{w}" height="28" fill="{BG}"/><rect width="6" height="28" fill="{color}"/>'
         f'<text x="18" y="19" font-size="12" font-weight="800" font-family="{MONO}" letter-spacing="1.5" fill="#E0E7FF">{text}</text>')
    write(f"btn_{name}.svg", svg(w, 28, s))
btn("portfolio", "PORTFOLIO", SKY); btn("contact", "CONTACT", PINK); btn("email", "EMAIL", PINK); btn("github", "GITHUB", "#C4B5FD")

# ======================= LIGHT MODE ASSETS =======================
LBG, LCARD, LIND, LIND3, LINK, LSUB, LAMB, LSKY, LPNK, LGRN = "#F8FAFC", "#FFFFFF", "#C7D2FE", "#6366F1", "#1E1B4B", "#475569", "#D97706", "#0284C7", "#DB2777", "#059669"

# --- HERO LIGHT ---
hl_defs = "".join(f'<filter id="lb{b}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{b}"/></filter>' for b in (6, 8, 14))
hl_defs += (f'<linearGradient id="lfade" x1="0" x2="1"><stop offset="0" stop-color="{LBG}" stop-opacity="0"/><stop offset=".10" stop-color="{LBG}"/><stop offset="1" stop-color="{LBG}"/></linearGradient>'
            '<linearGradient id="lttl" x1="0" x2="1"><stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#9333EA"/></linearGradient>')
bl = f'<image width="{W}" height="{H}" href="{img64(os.path.join(HERE, "src", "hero_light_base.jpg"), "image/jpeg")}"/>'
# sun glow + RGB PC tower glow
bl += f'<ellipse class="pulse" cx="668" cy="78" rx="46" ry="46" fill="#FEF08A" filter="url(#lb14)" style="mix-blend-mode:screen"/>'
bl += f'<ellipse class="flick" cx="1085" cy="345" rx="22" ry="38" fill="#F472B6" filter="url(#lb8)" style="mix-blend-mode:screen"/>'
bl += f'<ellipse class="flick" cx="1085" cy="372" rx="16" ry="16" fill="#22D3EE" filter="url(#lb6)" style="animation-delay:1.1s;mix-blend-mode:screen"/>'
# scrolling code on both monitors
lcss = ""
for (x, y, w, h, bgc, seed, sp) in [(98, 160, 82, 96, "#2A375A", 11, 6), (822, 170, 92, 88, "#253356", 12, 7)]:
    body, c = code_screen(x, y, w, h, bgc, seed, sp); bl += body; lcss += c
# ticking 00:00 -> 99:99 digital counter (+1/s)
bl += counter_clock()
# steaming coffee
for dx, d in [(0, 0), (6, 1.2), (-5, 2.4)]:
    bl += f'<g class="steam" style="animation-delay:{d}s"><rect x="{289+dx}" y="372" width="5" height="5" fill="#FFFFFF"/><rect x="{293+dx}" y="368" width="4" height="4" fill="#E2E8F0"/></g>'
# subtle daylight sparkles on right panel
random.seed(19)
for _ in range(22):
    x, y = random.randrange(1220, 1780, 4), random.randrange(18, 428, 4)
    bl += f'<rect class="tw" x="{x}" y="{y}" width="{random.choice([3,4])}" height="{random.choice([3,4])}" fill="{random.choice([LIND3, LAMB, LPNK, LSKY])}" style="animation-delay:{random.random()*3:.2f}s"/>'
# typed text on right panel (same layout as dark)
T = 14
def cxl(wd): return 1430 - wd / 2
bl += typed(cxl(330), 150, "Hi there!", 0.3, 0.14, T, 66, "url(#lttl)", 330, 800)
bl += f'<g class="wave"><text x="{cxl(330)+352}" y="150" font-size="58">👋</text></g>'
bl += typed(cxl(372), 222, "I\'m a Developer", 2.4, 0.12, T, 46, LINK, 372, 700)
bl += typed(cxl(430), 282, "Code · Build · Explore · Repeat", 4.9, 0.08, T, 24, "#334155", 430, 600)
bl += f'<rect class="bl" x="{cxl(430)+436}" y="262" width="12" height="24" fill="{LAMB}"/>'
bl += f'<text x="1430" y="340" text-anchor="middle" font-size="15" font-family="{MONO}" fill="{LIND3}" class="pulse">&gt; lofi.play() ♪</text>'
write("hero_light.svg", svg(W, H, bl, hl_defs, lcss))

# --- SECTION TITLES LIGHT ---
def title_light(name, text, color=LSKY, w=880):
    tw = len(text) * 17
    s = f'<rect width="{w}" height="80" fill="{LBG}"/><g transform="translate(0,22)">'
    s += f'<rect x="16" y="12" width="8" height="28" fill="{color}"/><rect x="24" y="12" width="4" height="28" fill="{LIND}"/>'
    s += typed(42, 36, text, 0.2, 0.1, 8, 26, LINK, tw, 800, MONO)
    s += f'<rect class="bl" x="{42+tw+6}" y="14" width="12" height="24" fill="{LAMB}"/>'
    s += f'<rect x="{42+tw+30}" y="25" width="{w-(42+tw+30)-24}" height="2" fill="{LIND}" opacity=".9"/>'
    s += f'<rect x="{w-24}" y="12" width="8" height="8" fill="{LAMB}"/><rect x="{w-32}" y="12" width="4" height="4" fill="{LPNK}"/></g>'
    write(f"title_{name}_light.svg", svg(w, 80, s))
title_light("about", "./about-me", LSKY); title_light("stack", "tech-stack --list", LIND3)
title_light("stats", "git log --stats", LPNK); title_light("contact", "ping --me", LAMB)

# --- ABOUT + INFO LIGHT ---
sa = f'<rect width="880" height="300" fill="{LCARD}"/><rect x="2" y="2" width="876" height="296" fill="none" stroke="{LIND3}" stroke-width="4"/>'
sa += f'<rect x="6" y="6" width="868" height="34" fill="#EEF2FF"/>'
for i, c in enumerate(["#F87171", "#FBBF24", "#4ADE80"]):
    sa += f'<rect x="{20+i*24}" y="16" width="12" height="12" fill="{c}"/>'
sa += f'<text x="440" y="29" text-anchor="middle" font-size="14" font-family="{MONO}" font-weight="700" fill="{LINK}">tien@dev: ~/about-me</text>'
for i, (t, c, st) in enumerate([("tien@dev:~$ ./about-me", LGRN, .2), ("&gt; Passionate Developer", LINK, 2.0), ("&gt; Love Clean Code &amp; Great UX", LINK, 3.6),
                                ("&gt; Always Learning", LINK, 5.6), ("&gt; Dream Big", LINK, 6.9)]):
    n = len(t.replace("&amp;", "&").replace("&gt;", ">"))
    sa += typed(30, 88 + i * 38, t, st, .07, 12, 20, c, n * 12, 700, MONO)
sa += f'<rect class="bl" x="30" y="{88+5*38-18}" width="12" height="22" fill="{LAMB}"/>'
body_lc, c_lc = code_screen(600, 60, 250, 210, "#1E293B", 19, 9)
sa += body_lc + f'<rect x="600" y="60" width="250" height="210" fill="none" stroke="{LIND3}" stroke-width="3"/>'
sa += f'<text x="725" y="256" text-anchor="middle" font-size="11" font-family="{MONO}" fill="{GOLD}" class="pulse">Keep coding… ✨</text>'

si = f'<rect width="540" height="300" fill="{LCARD}"/><rect x="2" y="2" width="536" height="296" fill="none" stroke="{LIND3}" stroke-width="4"/>'
si += f'<rect x="6" y="6" width="528" height="34" fill="#EEF2FF"/><text x="20" y="29" font-size="14" font-family="{MONO}" font-weight="700" fill="{LINK}">profile.yml</text>'
for i, (k, v, c) in enumerate([("location", "Vietnam (UTC+7)", LSKY), ("role", "Full-Stack Developer", LIND3), ("focus", "Web apps &amp; Cloud edge", LPNK),
                               ("fuel", "Lofi beats + coffee", LAMB), ("learning", "System design", LGRN), ("ask_me", "React · Node · TS", LSKY)]):
    y = 82 + i * 34
    si += f'<rect x="22" y="{y-12}" width="8" height="8" fill="{c}"/><text x="42" y="{y}" font-size="16" font-family="{MONO}" font-weight="700" fill="{LSUB}">{k}:</text>'
    si += f'<text x="160" y="{y}" font-size="16" font-family="{MONO}" font-weight="700" fill="{LINK}">{v}</text>'
si += f'<rect class="bl" x="22" y="{82+6*34-10}" width="10" height="16" fill="{LAMB}"/>'
write("about_all_light.svg", svg(1440, 300, f'<rect width="1440" height="300" fill="{LBG}"/><g>{sa}</g><g transform="translate(900,0)">{si}</g>', "", c_lc))

# --- BUTTONS LIGHT ---
def btn_light(name, text, color):
    w = 26 + len(text) * 10 + 14
    s = (f'<rect width="{w}" height="28" fill="#EEF2FF"/><rect width="6" height="28" fill="{color}"/>'
         f'<rect x="0.5" y="0.5" width="{w-1}" height="27" fill="none" stroke="{LIND}"/>'
         f'<text x="18" y="19" font-size="12" font-weight="800" font-family="{MONO}" letter-spacing="1.5" fill="{LINK}">{text}</text>')
    write(f"btn_{name}_light.svg", svg(w, 28, s))
btn_light("portfolio", "PORTFOLIO", LSKY); btn_light("email", "EMAIL", LPNK); btn_light("github", "GITHUB", LIND3)

# --- FOOTER LIGHT ---
random.seed(21)
fl = f'<rect width="880" height="120" fill="#E0F2FE"/>'
# pixel clouds
for cx_, cy_ in [(110, 26), (340, 20), (620, 28), (790, 22)]:
    fl += f'<g class="drift" style="animation-delay:{(cx_%5)*.8}s"><rect x="{cx_}" y="{cy_}" width="44" height="10" fill="#FFFFFF"/><rect x="{cx_+8}" y="{cy_-6}" width="26" height="6" fill="#FFFFFF"/></g>'
for col, hmax in [("#C7D2FE", 66), ("#A5B4FC", 44)]:
    x = -random.randrange(0, 30)
    while x < 880:
        bw = random.choice([28, 36, 44, 56]); bh = random.randrange(16, hmax, 4)
        fl += f'<rect x="{x}" y="{120-bh}" width="{bw}" height="{bh}" fill="{col}"/>'
        for wy in range(120 - bh + 6, 116, 10):
            for wx in range(x + 5, x + bw - 6, 9):
                if random.random() < .35:
                    fl += f'<rect x="{wx}" y="{wy}" width="4" height="5" fill="#F8FAFC"/>'
        x += bw + random.choice([0, 4])
fl += f'<text x="440" y="42" text-anchor="middle" font-size="16" font-family="{MONO}" font-weight="700" fill="{LINK}">Thanks for visiting · Keep coding…</text>'
write("footer_light.svg", svg(880, 120, fl))

# ======================= ISOMETRIC TECH STACK (TRANSPARENT EXTERIOR) =======================
def build_iso_stack():
    IW, IH = 1600, 622
    bg_href = img64(os.path.join(HERE, "src", "stack_iso_cutout.png"), "image/png")
    icss = """
    @keyframes floatCard{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
    .fcard{animation:floatCard 3.2s ease-in-out infinite}
    @keyframes ledBlink{0%,100%{opacity:.2}50%{opacity:1}}
    .led{animation:ledBlink 1.6s steps(1) infinite}
    @keyframes holo{0%,100%{opacity:.35;transform:scale(1)}50%{opacity:.85;transform:scale(1.06)}}
    .holo{transform-box:fill-box;transform-origin:center;animation:holo 2.8s ease-in-out infinite}
    """
    idefs = (
        '<filter id="fsh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="4" stdDeviation="2.5" flood-color="#0B1021" flood-opacity="0.5"/></filter>'
        '<filter id="ib8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
        '<filter id="ib4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>'
    )
    # Transparent exterior: no background rect so it adapts natively to GitHub Dark & Light Mode
    body = f'<image width="{IW}" height="{IH}" href="{bg_href}" style="image-rendering:pixelated"/>'

    # --- Animated data packets along overhead conduits & bottom cable bridges (y shifted -62) ---
    paths = [
        ("p1", "M285,43 L540,156 L572,142 L795,40 L1052,156 L1085,142 L1312,40", "#38BDF8", "5.5s", "0s"),
        ("p2", "M285,43 L540,156 L572,142 L795,40 L1052,156 L1085,142 L1312,40", "#FBBF24", "5.5s", "2.7s"),
        ("p3", "M465,518 L500,534 L585,534 L622,518", "#4ADE80", "2.6s", "0.4s"),
        ("p4", "M972,518 L1008,534 L1095,534 L1132,518", "#F472B6", "2.6s", "1.2s"),
    ]
    for pid, d, col, dur, beg in paths:
        idefs += f'<path id="{pid}" d="{d}"/>'
        body += (f'<circle r="4.5" fill="{col}" filter="url(#ib4)">'
                 f'<animateMotion dur="{dur}" begin="{beg}" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion></circle>')

    # --- Blinking server rack LEDs (y shifted -62) ---
    leds = [
        (595, 228, "#4ADE80", 0.0), (595, 242, "#38BDF8", 0.5), (632, 212, "#FBBF24", 0.9),
        (672, 194, "#4ADE80", 1.2), (770, 404, "#F87171", 0.3), (770, 418, "#FBBF24", 1.1),
        (850, 362, "#4ADE80", 0.7), (866, 478, "#38BDF8", 0.2), (898, 464, "#4ADE80", 0.8),
        (930, 448, "#FBBF24", 1.4), (1380, 358, "#4ADE80", 0.4), (1412, 342, "#38BDF8", 1.0),
        (1536, 274, "#F87171", 0.6), (1536, 290, "#4ADE80", 1.3),
    ]
    for lx, ly, col, dl in leds:
        body += f'<rect class="led" x="{lx}" y="{ly}" width="4" height="4" fill="{col}" style="animation-delay:{dl}s"/>'

    # --- Hologram & DevOps wall screen ambient glow ---
    body += '<ellipse class="holo" cx="1388" cy="480" rx="34" ry="28" fill="#38BDF8" filter="url(#ib8)" style="mix-blend-mode:screen"/>'
    body += '<ellipse class="pulse" cx="1442" cy="153" rx="68" ry="38" fill="#38BDF8" filter="url(#ib8)" style="mix-blend-mode:screen;opacity:.25"/>'

    SKILL_LIGHT = {"react", "ts", "nextjs", "tailwind", "vite", "nodejs", "nestjs", "postgres", "cloudflare", "docker", "git", "linux", "vscode", "postman"}
    def get_icon(key):
        if key in SKILL_LIGHT:
            return img64(os.path.join(HERE, "icons_light", f"{key}.svg"), "image/svg+xml")
        if key == "python":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M15.8 3C11.2 3 11.5 5 11.5 5v3.2h5v1H9.2S5 8.7 5 14.3s3.6 5.4 3.6 5.4h2.2v-2.8s-.1-3.6 3.5-3.6h6.1s3.4.1 3.4-3.3V6.3S24.3 3 15.8 3zm-3.2 2a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2z" fill="#3776AB"/><path d="M16.2 29c4.6 0 4.3-2 4.3-2v-3.2h-5v-1h7.3s4.2.5 4.2-5.1-3.6-5.4-3.6-5.4h-2.2v2.8s.1 3.6-3.5 3.6h-6.1s-3.4-.1-3.4 3.3v3.7S7.7 29 16.2 29zm3.2-2a1.1 1.1 0 1 1 0-2.2 1.1 1.1 0 0 1 0 2.2z" fill="#FFD43B"/></svg>'
        elif key == "tanstack":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#FEF3C7"/><circle cx="16" cy="12" r="7" fill="#F59E0B"/><path d="M4 25 Q16 17 28 25 L28 29 L4 29 Z" fill="#10B981"/><path d="M16 21 L16 11 M16 11 L9 14 M16 11 L23 14 M16 11 L12 8 M16 11 L20 8" stroke="#065F46" stroke-width="2" stroke-linecap="round" fill="none"/></svg>'
        elif key == "zustand":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="8" cy="10" r="4.2" fill="#78350F"/><circle cx="24" cy="10" r="4.2" fill="#78350F"/><circle cx="8" cy="10" r="2" fill="#D97706"/><circle cx="24" cy="10" r="2" fill="#D97706"/><circle cx="16" cy="17.5" r="10.5" fill="#92400E"/><ellipse cx="16" cy="20.5" rx="5.5" ry="4.2" fill="#FDE68A"/><circle cx="11.8" cy="15.2" r="1.7" fill="#111"/><circle cx="20.2" cy="15.2" r="1.7" fill="#111"/><ellipse cx="16" cy="19.2" rx="2.2" ry="1.6" fill="#451A03"/></svg>'
        elif key == "antigravity":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><defs><linearGradient id="ag" x1="0" y1="1" x2="1" y2="0"><stop offset="0%" stop-color="#4285F4"/><stop offset="35%" stop-color="#34A853"/><stop offset="70%" stop-color="#FBBC05"/><stop offset="100%" stop-color="#EA4335"/></linearGradient></defs><path d="M6 26 C10 12 13 6 16 6 C19 6 22 12 26 26 C23 22 19.5 19.5 16 19.5 C12.5 19.5 9 22 6 26 Z" fill="url(#ag)"/></svg>'
        else:
            return img64(os.path.join(HERE, "icons_iso", f"{key}.svg"), "image/svg+xml")
        return "data:image/svg+xml;base64," + base64.b64encode(raw.encode()).decode()

    # --- 30 Isometric Floating Speech-Bubble Cards: (key, label, cx, cy, skewY_deg) ---
    # y values already shifted by -62 for the cropped 1600x622 canvas
    CARDS = [
        # Frontend Workshop (11)
        ("react", "React", 92, 168, -20), ("ts", "TypeScript", 174, 126, -20), ("nextjs", "Next.js", 262, 82, -20),
        ("antdesign", "Ant Design", 408, 136, 20), ("tailwind", "Tailwind", 500, 182, 20),
        ("vite", "Vite", 286, 212, -16), ("tanstack", "TanStack", 282, 308, -16), ("shadcnui", "Shadcn UI", 374, 280, -16),
        ("threejs", "Three.js", 146, 394, -18), ("zustand", "Zustand", 310, 458, 0), ("pnpm", "pnpm", 434, 382, 0),
        # Backend Server Room (9)
        ("nodejs", "Node.js", 632, 150, -20), ("nestjs", "NestJS", 724, 112, -20), ("postgres", "Postgres", 798, 86, 0),
        ("python", "Python", 720, 250, 0), ("strapi", "Strapi", 802, 200, 0), ("socketio", "Socket.IO", 886, 162, -18),
        ("redis", "Redis", 790, 324, 0), ("mongodb", "MongoDB", 872, 314, 0), ("elasticsearch", "Elasticsearch", 944, 246, -18),
        # DevOps & Cloud Control (10)
        ("docker", "Docker", 1124, 182, -20), ("git", "Git", 1192, 142, -20), ("linux", "Linux", 1276, 96, -20),
        ("vscode", "VS Code", 1236, 274, 18), ("nginx", "Nginx", 1334, 224, 18), ("postman", "Postman", 1314, 334, 18),
        ("cloudflare", "Cloudflare", 1166, 404, 18), ("traefik", "Traefik", 1262, 414, 18),
        ("codex", "Codex", 1382, 404, 0), ("antigravity", "Antigravity", 1480, 350, -18),
    ]
    for idx, (key, label, cx_, cy_, skew) in enumerate(CARDS):
        cw, ch = (72, 58) if len(label) <= 9 else (82, 58)
        hw, hh = cw / 2, ch / 2
        href = get_icon(key)
        delay = (idx * 0.23) % 3.2
        # Speech bubble path centered at (0,0) with bottom arrow pointer
        r = 7
        bubble = (f"M {-hw+r},{-hh} L {hw-r},{-hh} Q {hw},{-hh} {hw},{-hh+r} "
                  f"L {hw},{hh-r} Q {hw},{hh} {hw-r},{hh} "
                  f"L 7,{hh} L 0,{hh+9} L -7,{hh} "
                  f"L {-hw+r},{hh} Q {-hw},{hh} {-hw},{hh-r} "
                  f"L {-hw},{-hh+r} Q {-hw},{-hh} {-hw+r},{-hh} Z")
        skew_attr = f' transform="skewY({skew})"' if skew else ""
        body += (
            f'<g transform="translate({cx_},{cy_})">'
            f'<g class="fcard" style="animation-delay:{delay:.2f}s" filter="url(#fsh)">'
            f'<g{skew_attr}>'
            f'<path d="{bubble}" fill="#F8FAFC" stroke="#1E293B" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<image x="-15" y="{-hh+6}" width="30" height="30" href="{href}"/>'
            f'<text x="0" y="{hh-7}" text-anchor="middle" font-size="10.2" font-weight="800" font-family="{SANS}" fill="#0F172A">{label}</text>'
            f'</g></g></g>'
        )

    out_svg = svg(IW, IH, body, idefs, icss)
    write("stack.svg", out_svg)

build_iso_stack()

# ======================= RPG INVENTORY TECH STACK V2 (DARK & LIGHT, BIGGER ICONS + CLEAN RIBBONS + BOTTOM ART) =======================
def build_rpg_stack_v2(dark=True):
    RW, RH = 957, 346
    src_name = "rpg_dark_v2.png" if dark else "rpg_light_v2.png"
    frames_href = img64(os.path.join(HERE, "src", src_name), "image/png")
    rcss = """
    @keyframes ledRun{to{stroke-dashoffset:-1280}}
    .ledrun{animation:ledRun 5s linear infinite}
    @keyframes slotGlow{0%,100%{opacity:.6}50%{opacity:1}}
    .sglow{animation:slotGlow 3.2s ease-in-out infinite}
    """
    rdefs = (
        '<filter id="rglow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.8" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<mask id="ledMask"><rect width="957" height="346" fill="#fff"/>'
        '<rect x="74" y="0" width="168" height="30" fill="#000"/>'
        '<rect x="395" y="0" width="168" height="30" fill="#000"/>'
        '<rect x="686" y="0" width="230" height="30" fill="#000"/></mask>'
    )

    SKILL_LIGHT = {"react", "ts", "nextjs", "tailwind", "vite", "figma", "nodejs", "nestjs", "postgres", "cloudflare", "docker", "git", "linux", "vscode", "postman"}
    DARK_INVERT = {"threejs", "socketio", "codex"}

    def rpg_icon(key):
        if key in SKILL_LIGHT:
            return img64(os.path.join(HERE, "icons_light", f"{key}.svg"), "image/svg+xml")
        if key == "python":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M15.8 3C11.2 3 11.5 5 11.5 5v3.2h5v1H9.2S5 8.7 5 14.3s3.6 5.4 3.6 5.4h2.2v-2.8s-.1-3.6 3.5-3.6h6.1s3.4.1 3.4-3.3V6.3S24.3 3 15.8 3zm-3.2 2a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2z" fill="#3776AB"/><path d="M16.2 29c4.6 0 4.3-2 4.3-2v-3.2h-5v-1h7.3s4.2.5 4.2-5.1-3.6-5.4-3.6-5.4h-2.2v2.8s.1 3.6-3.5 3.6h-6.1s-3.4-.1-3.4 3.3v3.7S7.7 29 16.2 29zm3.2-2a1.1 1.1 0 1 1 0-2.2 1.1 1.1 0 0 1 0 2.2z" fill="#FFD43B"/></svg>'
        elif key == "tanstack":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#FEF3C7"/><circle cx="16" cy="12" r="7" fill="#F59E0B"/><path d="M4 25 Q16 17 28 25 L28 29 L4 29 Z" fill="#10B981"/><path d="M16 21 L16 11 M16 11 L9 14 M16 11 L23 14 M16 11 L12 8 M16 11 L20 8" stroke="#065F46" stroke-width="2" stroke-linecap="round" fill="none"/></svg>'
        elif key == "zustand":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="8" cy="10" r="4.2" fill="#78350F"/><circle cx="24" cy="10" r="4.2" fill="#78350F"/><circle cx="8" cy="10" r="2" fill="#D97706"/><circle cx="24" cy="10" r="2" fill="#D97706"/><circle cx="16" cy="17.5" r="10.5" fill="#92400E"/><ellipse cx="16" cy="20.5" rx="5.5" ry="4.2" fill="#FDE68A"/><circle cx="11.8" cy="15.2" r="1.7" fill="#111"/><circle cx="20.2" cy="15.2" r="1.7" fill="#111"/><ellipse cx="16" cy="19.2" rx="2.2" ry="1.6" fill="#451A03"/></svg>'
        elif key == "antigravity":
            raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><defs><linearGradient id="ag" x1="0" y1="1" x2="1" y2="0"><stop offset="0%" stop-color="#4285F4"/><stop offset="35%" stop-color="#34A853"/><stop offset="70%" stop-color="#FBBC05"/><stop offset="100%" stop-color="#EA4335"/></linearGradient></defs><path d="M6 26 C10 12 13 6 16 6 C19 6 22 12 26 26 C23 22 19.5 19.5 16 19.5 C12.5 19.5 9 22 6 26 Z" fill="url(#ag)"/></svg>'
        else:
            raw = open(os.path.join(HERE, "icons_iso", f"{key}.svg")).read()
            if key in DARK_INVERT:
                raw = raw.replace("#111827", "#F8FAFC").replace("currentColor", "#F8FAFC").replace('fill="#000"', 'fill="#F8FAFC"')
        return "data:image/svg+xml;base64," + base64.b64encode(raw.encode()).decode()

    GROUPS = [
        (2, "#38BDF8" if dark else "#2563EB", "#7DD3FC" if dark else "#0284C7", "#0C2136" if dark else "#1E293B", [
            ("react", "React"), ("ts", "TypeScript"), ("nextjs", "Next.js"), ("antdesign", "Ant Design"),
            ("tailwind", "Tailwind"), ("vite", "Vite"), ("figma", "Figma"), ("tanstack", "TanStack"),
            ("threejs", "Three.js"), ("zustand", "Zustand"), ("pnpm", "pnpm"), ("playwright", "Playwright"),
        ]),
        (323, "#C084FC" if dark else "#BE185D", "#F472B6" if dark else "#DB2777", "#1F1238" if dark else "#4C1D24", [
            ("nodejs", "Node.js"), ("nestjs", "NestJS"), ("postgres", "Postgres"), ("python", "Python"),
            ("strapi", "Strapi"), ("socketio", "Socket.IO"), ("redis", "Redis"), ("mongodb", "MongoDB"),
            ("elasticsearch", "Elasticsearch"),
        ]),
        (644, "#34D399" if dark else "#047857", "#6EE7B7" if dark else "#059669", "#0D282C" if dark else "#134E4A", [
            ("docker", "Docker"), ("git", "Git"), ("linux", "Linux"), ("vscode", "VS Code"),
            ("postman", "Postman"), ("nginx", "Nginx"), ("cloudflare", "Cloudflare"), ("traefik", "Traefik"),
            ("codex", "Codex"), ("antigravity", "Antigravity"),
        ]),
    ]

    body = f'<image width="{RW}" height="{RH}" href="{frames_href}" style="image-rendering:pixelated"/>'
    txt_col = "#FFFFFF" if dark else "#1E1B4B"
    out_bd = "#090D1C" if dark else "#334155"

    idx = 0
    for gi, (gx, col, hi_col, slot_bg, items) in enumerate(GROUPS):
        body += (
            f'<g mask="url(#ledMask)"><rect class="ledrun" x="{gx}" y="17" width="311" height="325" fill="none" '
            f'stroke="{hi_col}" stroke-width="3" stroke-dasharray="120 1160" stroke-linecap="square" '
            f'filter="url(#rglow)" style="animation-delay:{-gi*1.6:.1f}s"/>'
            f'<rect class="ledrun" x="{gx}" y="17" width="311" height="325" fill="none" '
            f'stroke="#FFFFFF" stroke-width="1.3" stroke-dasharray="45 1235" stroke-linecap="square" '
            f'style="animation-delay:{-gi*1.6:.1f}s"/></g>'
        )
        # Bigger icons (50x50 inside 66x56 slots, minimal padding) + bigger bold text (12.5px), fits cleanly above bottom art!
        for k, (ikey, ilab) in enumerate(items):
            col_i, row_i = k % 4, k // 4
            sx = gx + 14 + col_i * 72
            sy = 42 + row_i * 78
            href = rpg_icon(ikey)
            delay = (idx * 0.19) % 3.0
            slot_path = (f"M {sx+3},{sy} L {sx+63},{sy} L {sx+63},{sy+3} L {sx+66},{sy+3} "
                         f"L {sx+66},{sy+53} L {sx+63},{sy+53} L {sx+63},{sy+56} L {sx+3},{sy+56} "
                         f"L {sx+3},{sy+53} L {sx},{sy+53} L {sx},{sy+3} L {sx+3},{sy+3} Z")
            # In Light Mode, dark monochrome icons stay crisp white inside the dark-tinted slot_bg
            body += (
                f'<path d="{slot_path}" fill="{slot_bg}" stroke="{out_bd}" stroke-width="3.5" shape-rendering="crispEdges"/>'
                f'<path class="sglow" d="{slot_path}" fill="none" stroke="{col}" stroke-width="2.5" shape-rendering="crispEdges" style="animation-delay:{delay:.2f}s"/>'
                f'<image x="{sx+12}" y="{sy+7}" width="42" height="42" href="{href}"/>'
                f'<text x="{sx+33}" y="{sy+70}" text-anchor="middle" font-size="12.5" font-weight="800" font-family="{SANS}" fill="{txt_col}">{ilab}</text>'
            )
            idx += 1

    write("stack_grid.svg" if dark else "stack_grid_light.svg", svg(RW, RH, body, rdefs, rcss))

build_rpg_stack_v2(dark=True)
build_rpg_stack_v2(dark=False)
print("done")
