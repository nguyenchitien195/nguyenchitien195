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
b += f'<rect x="1160" y="0" width="{W-1160}" height="{H}" fill="url(#fade)"/>'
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
# digital clock (7-seg), ticks every minute from generation time (Vietnam, UTC+7)
SEG = {"0":"abcdef","1":"bc","2":"abdeg","3":"abcdg","4":"bcfg","5":"acdfg","6":"acdefg","7":"abc","8":"abcdefg","9":"abcfg"}
def seg_rects(x, y):  # 7px wide, 14px tall digit
    return {"a":(x+1,y,5,2),"b":(x+5,y+1,2,6),"c":(x+5,y+7,2,6),"d":(x+1,y+12,5,2),"e":(x,y+7,2,6),"f":(x,y+1,2,6),"g":(x+1,y+6,5,2)}
start_min = 0
b += '<rect x="853" y="285" width="46" height="22" fill="#0C2431"/>'
for k, dx in enumerate([856, 865, 881, 890]):
    for sname, (rx_, ry_, rw_, rh_) in seg_rects(dx, 289).items():
        def digit_at(m):
            m %= 1440; hh, mm = divmod(m, 60); return f"{hh:02d}{mm:02d}"[k]
        times, vals, prev = [], [], None
        for m in range(1440):
            v = 1 if sname in SEG[digit_at(start_min + m)] else 0
            if v != prev: times.append(m / 1440); vals.append(v); prev = v
        if times[0] != 0: times.insert(0, 0); vals.insert(0, vals[0])
        b += (f'<rect x="{rx_}" y="{ry_}" width="{rw_}" height="{rh_}" fill="#67E8F9" opacity="{vals[0]}">'
              f'<animate attributeName="opacity" dur="86400s" repeatCount="indefinite" calcMode="discrete" keyTimes="{";".join(f"{t:.6f}" for t in times)}" values="{";".join(map(str, vals))}"/></rect>')
b += '<g class="bl"><rect x="876" y="292" width="2" height="2" fill="#67E8F9"/><rect x="876" y="299" width="2" height="2" fill="#67E8F9"/></g>'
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

# ======================= TECH STACK PANEL =======================
def tile(x, y, icon_key, cap, color, i):
    href = img64(os.path.join(HERE, "icons", f"{icon_key}.svg"), "image/svg+xml")
    t = f'<g class="drift" style="animation-delay:{i*.4}s">'
    t += f'<image x="{x+4}" y="{y+4}" width="64" height="64" href="{href}"/></g>'
    t += f'<text x="{x+36}" y="{y+88}" text-anchor="middle" font-size="12" font-weight="700" font-family="{MONO}" fill="#CBD5E1">{cap}</text>'
    return t
COLS = [("FRONTEND", SKY, [("react", "React", "#61DAFB"), ("ts", "TypeScript", "#3B82F6"), ("nextjs", "Next.js", "#F8FAFC"), ("tailwind", "Tailwind", "#38BDF8"), ("vite", "Vite", "#A78BFA"), ("figma", "Figma", "#F472B6")]),
        ("BACKEND", PINK, [("nodejs", "Node.js", "#84CC16"), ("nestjs", "NestJS", "#F43F5E"), ("postgres", "Postgres", "#60A5FA"), ("cloudflare", "Cloudflare", "#FB923C"), ("vercel", "Vercel", "#F8FAFC"), ("supabase", "Supabase", "#34D399")]),
        ("DEVOPS &amp; TOOLS", GREEN, [("docker", "Docker", "#38BDF8"), ("git", "Git", "#FB7185"), ("github", "GitHub", "#C4B5FD"), ("linux", "Linux", "#FBBF24"), ("vscode", "VS Code", "#38BDF8"), ("postman", "Postman", "#FB923C")])]
W5, H5 = 880, 330
s = f'<rect width="{W5}" height="{H5}" fill="{BG}"/><rect x="2" y="2" width="{W5-4}" height="{H5-4}" fill="none" stroke="{IND}" stroke-width="3"/>'
n = 0
for ci_, (name, col, items) in enumerate(COLS):
    x0 = 24 + ci_ * 284
    s += f'<rect x="{x0}" y="22" width="260" height="36" fill="#161B45"/><rect x="{x0}" y="22" width="8" height="36" fill="{col}"/>'
    s += f'<text x="{x0+22}" y="46" font-size="16" font-weight="800" font-family="{MONO}" fill="{col}">{name}</text>'
    for k, (lab, cap, c) in enumerate(items):
        s += tile(x0 + 8 + (k % 3) * 84, 78 + (k // 3) * 110, lab, cap, c, n); n += 1
    if ci_ < 2: s += f'<rect x="{x0+272}" y="30" width="2" height="270" fill="{IND}" opacity=".7"/>'
write("stack.svg", svg(W5, H5, s))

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
bl += f'<rect x="1140" y="0" width="{W-1140}" height="{H}" fill="url(#lfade)"/>'
# sun glow + RGB PC tower glow
bl += f'<ellipse class="pulse" cx="668" cy="78" rx="46" ry="46" fill="#FEF08A" filter="url(#lb14)" style="mix-blend-mode:screen"/>'
bl += f'<ellipse class="flick" cx="1085" cy="345" rx="22" ry="38" fill="#F472B6" filter="url(#lb8)" style="mix-blend-mode:screen"/>'
bl += f'<ellipse class="flick" cx="1085" cy="372" rx="16" ry="16" fill="#22D3EE" filter="url(#lb6)" style="animation-delay:1.1s;mix-blend-mode:screen"/>'
# scrolling code on both monitors
lcss = ""
for (x, y, w, h, bgc, seed, sp) in [(98, 160, 82, 96, "#2A375A", 11, 6), (822, 170, 92, 88, "#253356", 12, 7)]:
    body, c = code_screen(x, y, w, h, bgc, seed, sp); bl += body; lcss += c
# ticking 00:00 digital clock
bl += '<rect x="853" y="285" width="46" height="22" fill="#0C2431"/>'
for k, dx in enumerate([856, 865, 881, 890]):
    for sname, (rx_, ry_, rw_, rh_) in seg_rects(dx, 289).items():
        def digit_at_l(m):
            m %= 1440; hh, mm = divmod(m, 60); return f"{hh:02d}{mm:02d}"[k]
        times, vals, prev = [], [], None
        for m in range(1440):
            v = 1 if sname in SEG[digit_at_l(m)] else 0
            if v != prev: times.append(m / 1440); vals.append(v); prev = v
        if times[0] != 0: times.insert(0, 0); vals.insert(0, vals[0])
        bl += (f'<rect x="{rx_}" y="{ry_}" width="{rw_}" height="{rh_}" fill="#67E8F9" opacity="{vals[0]}">'
               f'<animate attributeName="opacity" dur="86400s" repeatCount="indefinite" calcMode="discrete" keyTimes="{";".join(f"{t:.6f}" for t in times)}" values="{";".join(map(str, vals))}"/></rect>')
bl += '<g class="bl"><rect x="876" y="292" width="2" height="2" fill="#67E8F9"/><rect x="876" y="299" width="2" height="2" fill="#67E8F9"/></g>'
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
bl += typed(cx(330), 150, "Hi there!", 0.3, 0.14, T, 66, "url(#lttl)", 330, 800)
bl += f'<g class="wave"><text x="{cx(330)+352}" y="150" font-size="58">👋</text></g>'
bl += typed(cx(372), 222, "I\'m a Developer", 2.4, 0.12, T, 46, LINK, 372, 700)
bl += typed(cx(430), 282, "Code · Build · Explore · Repeat", 4.9, 0.08, T, 24, LSUB, 430, 500)
bl += f'<rect class="bl" x="{cx(430)+436}" y="262" width="12" height="24" fill="{LAMB}"/>'
bl += f'<text x="1490" y="340" text-anchor="middle" font-size="15" font-family="{MONO}" fill="{LIND3}" class="pulse">&gt; lofi.play() ♪</text>'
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

# --- TECH STACK LIGHT ---
sl = f'<rect width="880" height="330" fill="{LBG}"/><rect x="2" y="2" width="876" height="326" fill="none" stroke="{LIND}" stroke-width="3"/>'
LCOLS = [("FRONTEND", LSKY, COLS[0][2]), ("BACKEND", LPNK, COLS[1][2]), ("DEVOPS &amp; TOOLS", LGRN, COLS[2][2])]
n = 0
for ci_, (name, col, items) in enumerate(LCOLS):
    x0 = 24 + ci_ * 284
    sl += f'<rect x="{x0}" y="22" width="260" height="36" fill="#EEF2FF"/><rect x="{x0}" y="22" width="8" height="36" fill="{col}"/>'
    sl += f'<text x="{x0+22}" y="46" font-size="16" font-weight="800" font-family="{MONO}" fill="{LINK}">{name}</text>'
    for k, (icon_key, cap, _c) in enumerate(items):
        tx, ty = x0 + 8 + (k % 3) * 84, 78 + (k // 3) * 110
        href = img64(os.path.join(HERE, "icons_light", f"{icon_key}.svg"), "image/svg+xml")
        sl += f'<g class="drift" style="animation-delay:{n*.4}s"><image x="{tx+4}" y="{ty+4}" width="64" height="64" href="{href}"/></g>'
        sl += f'<text x="{tx+36}" y="{ty+88}" text-anchor="middle" font-size="12" font-weight="700" font-family="{MONO}" fill="{LINK}">{cap}</text>'
        n += 1
    if ci_ < 2: sl += f'<rect x="{x0+272}" y="30" width="2" height="270" fill="{LIND}" opacity=".9"/>'
write("stack_light.svg", svg(880, 330, sl))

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
print("done")
