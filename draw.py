#!/usr/bin/env python3
"""The World Today — Saturday 5 December 2026. Code-drawn broadsheet front page."""
from PIL import Image, ImageDraw, ImageFont
import math, os

S = 2
W, H = 1024, 1024
PAPER = (246, 240, 226)
INK = (26, 23, 20)
RED = (139, 30, 30)
SLATE = (84, 112, 130)
SLATE_LT = (176, 196, 206)
CREAM_DK = (232, 222, 198)
GREY = (90, 84, 76)
GOLD = (176, 132, 52)
WHITE = (255, 253, 248)
TEAL = (46, 110, 108)
RUST = (190, 96, 44)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, int(size * S))

serif_b = lambda s: F("DejaVuSerif-Bold.ttf", s)
serif = lambda s: F("DejaVuSerif.ttf", s)
sans_b = lambda s: F("DejaVuSans-Bold.ttf", s)
sans = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W * S, H * S), PAPER)
d = ImageDraw.Draw(img)

def X(v): return v * S
def rect(x, y, x2, y2, **kw): d.rectangle([X(x), X(y), X(x2), X(y2)], **kw)
def line(pts, **kw): d.line([(X(a), X(b)) for a, b in pts], **kw)
def ell(x, y, x2, y2, **kw): d.ellipse([X(x), X(y), X(x2), X(y2)], **kw)
def poly(pts, **kw): d.polygon([(X(a), X(b)) for a, b in pts], **kw)
def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((X(x), X(y)), s, font=font, fill=fill, anchor=anchor)
def tw(s, font):
    b = d.textbbox((0, 0), s, font=font)
    return (b[2] - b[0]) / S

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, maxw, lh, fill=INK, maxlines=4):
    lines = wrap(text, font, maxw)[:maxlines]
    for i, ln in enumerate(lines):
        txt(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh

def kicker(x, y, s):
    rect(x, y + 2, x + 10, y + 13, fill=RED)
    txt(x + 16, y, s, sans_b(14), RED)

def starburst(cx, cy, r1, r2, n=12, fill=(232, 150, 40), outline=RUST):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        r = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    poly(pts, fill=fill, outline=outline, width=int(2 * S))

def star(cx, cy, r, fill=RED):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    poly(pts, fill=fill)

def figure(cx, cy, h, suit, turn=False, hand_out=False):
    # head
    ell(cx - 9, cy, cx + 9, cy + 18, fill=(232, 196, 160), outline=INK, width=int(1.5 * S))
    # body suit
    rect(cx - 13, cy + 19, cx + 13, cy + h, fill=suit, outline=INK, width=int(1.5 * S))
    # shirt + tie
    poly([(cx - 4, cy + 15), (cx + 4, cy + 15), (cx, cy + 30)], fill=WHITE)
    rect(cx - 1.5, cy + 18, cx + 1.5, cy + 32, fill=RED)
    if hand_out:
        line([(cx + 10, cy + 24), (cx + 30, cy + 30)], fill=INK, width=int(4 * S))
        ell(cx + 28, cy + 26, cx + 36, cy + 34, fill=(232, 196, 160), outline=INK, width=int(1.2 * S))
    if turn:
        line([(cx - 10, cy + 24), (cx - 26, cy + 14)], fill=INK, width=int(4 * S))
        ell(cx - 32, cy + 7, cx - 23, cy + 16, fill=(232, 196, 160), outline=INK, width=int(1.2 * S))

# ---------- Masthead ----------
rect(0, 0, W, 118, fill=PAPER)
line([(24, 10), (1000, 10)], fill=INK, width=int(3 * S))
txt(512, 18, "THE WORLD TODAY", serif_b(54), INK, anchor="ma")
txt(512, 78, "Saturday, 5 December 2026  ·  The day's world news on one page", sans_b(16), GREY, anchor="ma")
line([(24, 104), (1000, 104)], fill=INK, width=int(2 * S))
line([(24, 109), (1000, 109)], fill=RED, width=int(3 * S))

# ---------- LEAD ----------
lx, ly, lw = 24, 124, 612
kicker(lx, ly, "ISRAEL")
para(lx, ly + 20, "EISENKOT REJECTS NETANYAHU'S LAST OFFER", serif_b(33), lw, 36, maxlines=2)
txt(lx, ly + 94, "Unity bid fails — Eisenkot set to form Israel's new government", sans_b(16), RED)
# graphic box
gx, gy, gw, gh = lx, ly + 120, lw, 138
rect(gx, gy, gx + gw, gy + gh, fill=(238, 232, 212), outline=GREY, width=int(1.5 * S))
# parliament building (left panel)
bx, by, bw = gx + 40, gy + 26, 300
poly([(bx - 10, by + 14), (bx + bw / 2, by - 8), (bx + bw + 10, by + 14)], fill=SLATE, outline=INK, width=int(1.5 * S))
rect(bx, by + 14, bx + bw, by + 54, fill=(220, 212, 190), outline=INK, width=int(1.5 * S))
for i in range(6):
    cx = bx + 30 + i * 48
    rect(cx - 5, by + 20, cx + 5, by + 50, fill=WHITE, outline=INK, width=int(1 * S))
# flag
line([(bx + bw / 2, by - 8), (bx + bw / 2, by - 24)], fill=INK, width=int(2 * S))
rect(bx + bw / 2, by - 24, bx + bw / 2 + 24, by - 14, fill=SLATE, outline=INK, width=int(1 * S))
# podiums + figures
figure(gx + 110, gy + 70, 42, (44, 52, 72), hand_out=True)
figure(gx + 270, gy + 70, 42, (72, 52, 44), turn=True)
rect(gx + 88, gy + 108, gx + 132, gy + 124, fill=(120, 96, 64), outline=INK, width=int(1.5 * S))
rect(gx + 248, gy + 108, gx + 292, gy + 124, fill=(120, 96, 64), outline=INK, width=int(1.5 * S))
txt(gx + 110, gy + 125, "NETANYAHU", sans_b(9), INK, anchor="ma")
txt(gx + 270, gy + 125, "EISENKOT", sans_b(9), INK, anchor="ma")
# bars right panel (separate white box)
px = gx + 380
rect(px, gy + 12, px + 212, gy + 126, fill=WHITE, outline=GREY, width=int(1.2 * S))
txt(px + 12, gy + 18, "BLOCS", sans_b(11), GREY)
rect(px + 12, gy + 38, px + 170, gy + 54, fill=TEAL, outline=INK, width=int(1 * S))
txt(px + 12, gy + 56, "Eisenkot bloc", sans_b(10), INK)
rect(px + 12, gy + 74, px + 100, gy + 90, fill=(150, 120, 80), outline=INK, width=int(1 * S))
txt(px + 12, gy + 92, "Netanyahu bloc", sans_b(10), INK)
mx = px + 148
for yy in range(int(gy + 34), int(gy + 94), 8):
    line([(mx, yy), (mx, yy + 5)], fill=RED, width=int(2 * S))
txt(mx, gy + 108, "majority", sans_b(9), RED, anchor="ma")
# body
para(lx, gy + gh + 10, "Netanyahu's last-minute unity offer has failed. Eisenkot is now expected to form the next government.", sans(17), lw, 21, maxlines=2)
line([(lx, 468), (lx + lw, 468)], fill=GREY, width=int(1.2 * S))
line([(648, 124), (648, 468)], fill=GREY, width=int(1.2 * S))

# ---------- STORY 2 SAROV ----------
sx, sy, sw = 664, 124, 336
kicker(sx, sy, "RUSSIA")
para(sx, sy + 20, "BLAST AT RUSSIA'S NUCLEAR RESEARCH CENTRE KILLS FIVE", serif_b(24), sw, 27, maxlines=3)
gx, gy, gw, gh = sx, sy + 106, sw, 118
rect(gx, gy, gx + gw, gy + gh, fill=(232, 234, 228), outline=GREY, width=int(1.5 * S))
rect(gx + 20, gy + 62, gx + 130, gy + 102, fill=(190, 188, 176), outline=INK, width=int(1.5 * S))
rect(gx + 140, gy + 48, gx + 250, gy + 102, fill=(205, 200, 186), outline=INK, width=int(1.5 * S))
rect(gx + 258, gy + 70, gx + 320, gy + 102, fill=(190, 188, 176), outline=INK, width=int(1.5 * S))
for wx in (36, 62, 88, 158, 186, 214):
    rect(gx + wx, gy + 72, gx + wx + 12, gy + 86, fill=SLATE_LT, outline=INK, width=int(1 * S))
starburst(gx + 195, gy + 38, 30, 15)
ell(gx + 184, gy + 27, gx + 206, gy + 49, fill=(255, 220, 120), outline=RUST, width=int(1.5 * S))
# trefoil badge
tx, ty, tr = gx + 300, gy + 30, 20
ell(tx - tr, ty - tr, tx + tr, ty + tr, fill=(250, 205, 60), outline=INK, width=int(2 * S))
ell(tx - 4, ty - 4, tx + 4, ty + 4, fill=INK)
for ang in (-90, 30, 150):
    a = math.radians(ang)
    px, py = tx + 11 * math.cos(a), ty + 11 * math.sin(a)
    ell(px - 6, py - 6, px + 6, py + 6, fill=INK)
rect(gx + gw / 2 - 34, gy + 102, gx + gw / 2 + 34, gy + 116, fill=(232, 234, 228))
txt(gx + gw / 2, gy + 103, "SAROV", sans_b(12), RED, anchor="ma")
para(sx, gy + gh + 8, "Five staff died in a munitions blast at Sarov, Russia's largest nuclear research centre. Officials say there is no radiation risk.", sans(16), sw, 20, maxlines=4)

# ---------- ROW 2 ----------
def row_story(x, y, w, kick, headline, body, graphic_fn, gside="left"):
    kicker(x, y, kick)
    hy = para(x, y + 20, headline, serif_b(22), w, 25, maxlines=3)
    gy = hy + 6
    gw, gh = 182, 92
    if gside == "left":
        graphic_fn(x, gy, gw, gh)
        para(x + gw + 12, gy + 2, body, sans(14), w - gw - 12, 17, maxlines=7)
    else:
        graphic_fn(x + w - gw, gy, gw, gh)
        para(x, gy + 2, body, sans(14), w - gw - 12, 17, maxlines=7)

def g_ukraine(x, y, w, h):
    rect(x, y, x + w, y + h, fill=(234, 238, 232), outline=GREY, width=int(1.5 * S))
    # simplified Ukraine outline
    pts = [(x+14,y+30),(x+48,y+14),(x+84,y+10),(x+116,y+18),(x+150,y+12),(x+172,y+28),(x+166,y+46),(x+132,y+58),(x+96,y+54),(x+60,y+62),(x+24,y+52)]
    poly(pts, fill=(196, 214, 196), outline=SLATE, width=int(2 * S))
    star(x + 90, y + 30, 9)
    txt(x + 90, y + 40, "KYIV", sans_b(9), INK, anchor="ma")
    for (mx, my) in [(x+60,y+22),(x+122,y+38),(x+104,y+50)]:
        starburst(mx, my, 9, 4.5, n=8)
    # embassy building with cracked window
    ex, ey = x + 132, y + 50
    rect(ex, ey, ex + 42, ey + 30, fill=WHITE, outline=INK, width=int(1.5 * S))
    poly([(ex-3,ey),(ex+21,ey-9),(ex+45,ey)], fill=SLATE, outline=INK, width=int(1.2 * S))
    rect(ex + 6, ey + 8, ex + 18, ey + 20, fill=SLATE_LT, outline=INK, width=int(1 * S))
    line([(ex+8,ey+9),(ex+13,ey+14),(ex+10,ey+17),(ex+16,ey+19)], fill=RED, width=int(1.5 * S))
    txt(ex + 30, ey + 10, "DE", sans_b(8), INK, anchor="ma")

def g_hormuz(x, y, w, h):
    rect(x, y, x + w, y + h, fill=(206, 224, 232), outline=GREY, width=int(1.5 * S))
    # Iran top
    poly([(x,y),(x+w,y),(x+w,y+18),(x+150,y+30),(x+90,y+26),(x+40,y+34),(x,y+28)], fill=(222, 208, 172), outline=INK, width=int(1.2 * S))
    txt(x + 105, y + 4, "IRAN", sans_b(10), INK, anchor="ma")
    # Oman/UAE bottom
    poly([(x,y+h),(x+w,y+h),(x+w,y+62),(x+140,y+58),(x+80,y+66),(x,y+60)], fill=(222, 208, 172), outline=INK, width=int(1.2 * S))
    txt(x + 105, y + h - 14, "OMAN · UAE", sans_b(9), INK, anchor="ma")
    # dashed shipping lane
    for xx in range(int(x + 8), int(x + w - 8), 14):
        line([(xx, y + 46), (xx + 8, y + 46)], fill=SLATE, width=int(2 * S))
    # drone boat + mine
    dx, dy = x + 120, y + 38
    poly([(dx-18,dy+8),(dx+18,dy+8),(dx+12,dy+16),(dx-12,dy+16)], fill=(60,60,60), outline=INK, width=int(1.2 * S))
    rect(dx - 4, dy, dx + 4, dy + 8, fill=(60,60,60))
    ell(dx + 22, dy + 2, dx + 36, dy + 16, fill=INK)
    for a in range(0, 360, 60):
        r = math.radians(a)
        line([(dx+29+6*math.cos(r), dy+9+6*math.sin(r)), (dx+29+11*math.cos(r), dy+9+11*math.sin(r))], fill=INK, width=int(2*S))
    # red X
    line([(dx-16,dy-8),(dx+16,dy+20)], fill=RED, width=int(3.5*S))
    line([(dx+16,dy-8),(dx-16,dy+20)], fill=RED, width=int(3.5*S))

row_story(24, 480, 480, "UKRAINE",
    "RUSSIAN STRIKES KILL 25 IN KYIV; GERMAN EMBASSY DAMAGED",
    "Russian airstrikes killed 25 people and damaged the German embassy in central Kyiv. London and Paris denied a purported leaders' call on the war after Moscow summoned their ambassadors.",
    g_ukraine, "left")
row_story(520, 480, 480, "STRAIT OF HORMUZ",
    "U.S. DESTROYS SECOND IRANIAN MINE DRONE IN HORMUZ",
    "U.S. forces destroyed another Iranian sea drone suspected of laying mines in the strait — the second this week, CENTCOM said.",
    g_hormuz, "right")
line([(508, 480), (508, 664)], fill=GREY, width=int(1.2 * S))
line([(24, 668), (1000, 668)], fill=GREY, width=int(1.2 * S))

# ---------- ROW 3 ----------
def g_papua(x, y, w, h):
    rect(x, y, x + w, y + h, fill=(206, 224, 232), outline=GREY, width=int(1.5 * S))
    # island blobs west->east
    ell(x+10, y+34, x+44, y+54, fill=(150,180,140), outline=SLATE, width=int(1.2*S))
    ell(x+50, y+44, x+86, y+60, fill=(150,180,140), outline=SLATE, width=int(1.2*S))
    ell(x+72, y+18, x+108, y+38, fill=(150,180,140), outline=SLATE, width=int(1.2*S))
    ell(x+112, y+40, x+136, y+56, fill=(150,180,140), outline=SLATE, width=int(1.2*S))
    # Papua highlighted
    poly([(x+140,y+30),(x+172,y+22),(x+192,y+34),(x+186,y+52),(x+156,y+58),(x+142,y+46)], fill=(216,90,70), outline=RED, width=int(2*S))
    txt(x + 166, y + 62, "PAPUA", sans_b(9), RED, anchor="ma")
    txt(x + 30, y + 6, "INDONESIA", sans_b(9), SLATE)

def g_kim(x, y, w, h):
    rect(x, y, x + w, y + h, fill=(238, 234, 216), outline=GREY, width=int(1.5 * S))
    pts = [(x+28,y+22),(x+98,y+34),(x+162,y+58)]
    for i in range(len(pts)-1):
        line([pts[i], pts[i+1]], fill=RED, width=int(2.5*S))
    for (px, py) in pts:
        ell(px-4, py-4, px+4, py+4, fill=WHITE, outline=RED, width=int(2*S))
    txt(x+28, y+6, "BEIJING", sans_b(9), INK, anchor="ma")
    txt(x+98, y+38, "DANDONG", sans_b(8), INK, anchor="ma")
    txt(x+162, y+64, "PYONGYANG", sans_b(8), INK, anchor="ma")
    # train icon
    tx, ty = x + 56, y + 18
    rect(tx, ty, tx + 30, ty + 12, fill=SLATE, outline=INK, width=int(1.2*S))
    rect(tx + 4, ty + 3, tx + 10, ty + 8, fill=WHITE)
    rect(tx + 14, ty + 3, tx + 20, ty + 8, fill=WHITE)
    ell(tx+4, ty+12, tx+11, ty+18, fill=INK); ell(tx+19, ty+12, tx+26, ty+18, fill=INK)
    # home marker
    hx, hy = x + 180, y + 46
    poly([(hx-8,hy),(hx,hy-8),(hx+8,hy)], fill=RED, outline=INK, width=int(1*S))
    rect(hx-6, hy, hx+6, hy+9, fill=WHITE, outline=INK, width=int(1*S))

# Papua with big 62 overlay handled in block: graphic left, big number inside body area top
kicker(24, 680, "INDONESIA")
hy = para(24, 700, "62 KILLED IN PAPUA UNREST", serif_b(26), 480, 30, maxlines=1)
g_papua(24, hy + 6, 200, 92)
txt(24 + 212, hy + 6, "62", serif_b(40), RED)
para(24 + 212, hy + 52, "At least 62 people have been killed in unrest across the Papua region this week, police said, amid protests over self-rule.", sans(15), 268, 18, maxlines=5)

kicker(520, 680, "KOREA–CHINA")
hy2 = para(520, 700, "KIM HOME FROM BEIJING AS XI PACT DEEPENS TIES", serif_b(22), 480, 25, maxlines=2)
gy2 = hy2 + 4
g_kim(520 + 280, gy2, 200, 92)
para(520, gy2 + 2, "Kim Jong Un returned to Pyongyang after his state visit to China, where he and Xi Jinping agreed to deepen cooperation.", sans(15), 268, 18, maxlines=6)
line([(508, 680), (508, 856)], fill=GREY, width=int(1.2 * S))
line([(24, 860), (1000, 860)], fill=GREY, width=int(1.2 * S))

# ---------- BRIEFS ----------
txt(24, 868, "AROUND THE WORLD", sans_b(16), RED)
rect(24, 890, 1000, 892, fill=RED)
briefs = [
    ("INDIA", "Central bank raises policy rate to 6% to fight inflation", "chart"),
    ("AFRICA", "Ebola outbreak passes 12,500 cases; 6,166 dead — Africa CDC", "cross"),
    ("CUBA", "Havana protests military jet over the capital as a 'flagrant' violation", "jet"),
    ("CLIMATE", "UN warns strongest El Niño on record pushes heat into uncharted territory", "sun"),
]
bw = 232
for i, (place, text, icon) in enumerate(briefs):
    x = 24 + i * (bw + 16)
    # icon
    ix, iy = x, 900
    if icon == "chart":
        line([(ix+2,iy+20),(ix+2,iy+2)], fill=INK, width=int(2*S))
        line([(ix+2,iy+20),(ix+24,iy+20)], fill=INK, width=int(2*S))
        line([(ix+4,iy+16),(ix+11,iy+10),(ix+16,iy+13),(ix+23,iy+4)], fill=TEAL, width=int(2.5*S))
        poly([(ix+23,iy+2),(ix+23,iy+9),(ix+17,iy+5)], fill=TEAL)
    elif icon == "cross":
        ell(ix, iy, ix+24, iy+24, fill=WHITE, outline=RED, width=int(2*S))
        rect(ix+9, iy+5, ix+15, iy+19, fill=RED); rect(ix+5, iy+9, ix+19, iy+15, fill=RED)
    elif icon == "jet":
        poly([(ix+2,iy+12),(ix+16,iy+6),(ix+24,iy+10),(ix+16,iy+13),(ix+8,iy+16)], fill=SLATE, outline=INK, width=int(1*S))
        rect(ix+2, iy+20, ix+7, iy+24, fill=GREY); rect(ix+10, iy+18, ix+15, iy+24, fill=GREY); rect(ix+18, iy+21, ix+23, iy+24, fill=GREY)
    else:
        ell(ix+4, iy, ix+20, iy+16, fill=(240,180,60), outline=RUST, width=int(1.5*S))
        for yy in (19, 23):
            pts = [(ix+2+j*4, iy+yy + (2 if j%2 else -1)) for j in range(6)]
            line(pts, fill=SLATE, width=int(2*S))
    txt(x + 30, 900, place, sans_b(14), INK)
    para(x, 926, text, sans(13), bw, 16, maxlines=3)

# ---------- Footer ----------
line([(24, 976), (1000, 976)], fill=INK, width=int(1.5 * S))
txt(512, 982, "THE WORLD TODAY · Saturday 5 December 2026 · From the day's wire reports", sans(12), GREY, anchor="ma")

out = img.resize((W, H), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(f"wrote {path} {os.path.getsize(path)} bytes")
