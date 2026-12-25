#!/usr/bin/env python3
"""Render a carousel or a single static post (1080x1350, Emerald and gold) from a JSON spec.
  python3 engine/make_post.py posts/<name>.json --preview     -> preview_post.jpg (contact sheet; read it before rendering)
  python3 engine/make_post.py posts/<name>.json out_dir        -> out_dir/slide-1.jpg ... (JPEG, 1080x1350)
The script exits non-zero if any text would overflow its slide, so a clipped slide can never be published.

Spec:
{"kind":"carousel"|"post", "name":"gstr9-late-fee", "caption":"...", "slides":[ slide, ... ]}
Slide types (every text field is plain text; lines wrap automatically):
 {"type":"cover",  "kicker":"6 DAYS LEFT", "title":"Do you have to file GSTR-9?", "sub":"FY 2025-26", "swipe":true}
 {"type":"points", "kicker":"WHO FILES", "title":"Your turnover decides it.", "items":[["Up to 2 crore","GSTR-9 is optional"],...], "note":"Verify before filing."}
 {"type":"table",  "kicker":"DUE DATES", "title":"Key dates", "rows":[["31 Dec 2026","GSTR-9 and 9C, FY 2025-26"],...], "note":"..."}
 {"type":"stat",   "kicker":"DUE DATE", "big":"31 DEC", "title":"GSTR-9 and 9C", "sub":"FY 2025-26, due date for both", "note":"..."}
 {"type":"close",  "title":"Save this for your filing week.", "cta":"Comment GST for the monthly checklist", "dated":true}
Closing line is always 'Consultancy Before Compliance'. Set "dated":true on any slide to print 'Verify before filing.' in its footer."""
import sys, os, json, math
import cairocffi as C
W, H = 1080, 1350
M = 90; CW = W - 2 * M; TOP = 250; BOT = 1235
LIGHT = dict(BG=(0.985,0.975,0.950), BG2=(0.93,0.95,0.92), INK=(0.03,0.17,0.14), ACC=(0.05,0.38,0.31), GOLD=(0.80,0.60,0.18),
             SOFT=(0.27,0.38,0.35), MUTED=(0.45,0.56,0.52), CARD=(1,1,1), BORDER=(0.84,0.88,0.84), TINT=(0.80,0.90,0.84), ON=(1,1,1))
DARK = dict(BG=(0.03,0.17,0.14), BG2=(0.05,0.27,0.22), INK=(0.97,0.95,0.90), ACC=(0.86,0.67,0.27), GOLD=(0.86,0.67,0.27),
            SOFT=(0.78,0.85,0.81), MUTED=(0.56,0.68,0.63), CARD=(0.07,0.27,0.22), BORDER=(0.14,0.38,0.31), TINT=(0.86,0.67,0.27), ON=(0.03,0.17,0.14))
class Overflow(Exception): pass

def font(c, size, bold=True):
    c.select_font_face("Poppins", C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def width(c, s, size, bold=True):
    font(c, size, bold); return c.text_extents(s)[4]
def wrap(c, s, size, maxw, bold=True):
    lines, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if width(c, t, size, bold) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    for l in lines:
        if width(c, l, size, bold) > maxw + 1: raise Overflow(f"word too wide at size {size}: {l!r}")
    return lines
def text(c, x, y, s, size, col, bold=True, align="l"):
    w = width(c, s, size, bold)
    if align == "c": x -= w / 2
    elif align == "r": x -= w
    c.set_source_rgb(*col); c.move_to(x, y); c.show_text(s)
def rr(c, x, y, w, h, r, fill=None, stroke=None, lw=2):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2); c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
    if fill is not None: c.set_source_rgb(*fill); c.fill_preserve() if stroke else c.fill()
    if stroke is not None: c.set_source_rgb(*stroke); c.set_line_width(lw); c.stroke()
    c.new_path()
def fit(c, s, size, maxw, maxlines, bold=True, minsize=34):
    """Largest size (down to minsize) at which s wraps into at most maxlines lines."""
    while size >= minsize:
        try:
            ls = wrap(c, s, size, maxw, bold)
            if len(ls) <= maxlines: return size, ls
        except Overflow: pass
        size -= 2
    raise Overflow(f"cannot fit {s!r} in {maxlines} lines at width {maxw}")

def base(c, P, n, i, dated):
    g = C.LinearGradient(0, 0, W*0.4, H); g.add_color_stop_rgb(0, *P["BG"]); g.add_color_stop_rgb(1, *P["BG2"]); c.set_source(g); c.paint()
    c.set_source_rgba(*P["ACC"], 0.07)
    for gx in range(1, 11):
        for gy in range(1, 14): c.arc(gx*100, gy*100, 2.4, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*P["TINT"], 0.5 if P is LIGHT else 0.07); c.arc(1000, 520, 360, 0, 2*math.pi); c.fill()
    c.set_source_rgb(*P["INK"]); c.set_line_width(4); c.arc(M+40, 130, 34, 0, 2*math.pi); c.stroke()
    text(c, M+40, 141, "CJ", 26, P["INK"], True, "c"); text(c, M+96, 128, "CA JAIDEEP", 26, P["INK"]); text(c, M+96, 160, "@jaideep.ca", 22, P["MUTED"], False)
    if n > 1: text(c, W-M, 141, f"{i+1}/{n}", 26, P["MUTED"], True, "r")
    foot = "Verify before filing." if dated else ""
    if foot: text(c, M, 1290, foot, 26, P["MUTED"], False)
    if n > 1 and i < n-1: text(c, W-M-44, 1290, "Swipe", 26, P["ACC"] if P is LIGHT else P["GOLD"], True, "r"); c.set_source_rgb(*(P["ACC"] if P is LIGHT else P["GOLD"])); c.set_line_width(4); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(W-M-32, 1281); c.line_to(W-M-6, 1281); c.move_to(W-M-16, 1270); c.line_to(W-M-4, 1281); c.line_to(W-M-16, 1292); c.stroke()
def kicker(c, P, y, s):
    if not s: return y
    text(c, M, y, s, 30, P["ACC"] if P is LIGHT else P["GOLD"]); rr(c, M, y+22, 90, 6, 3, P["GOLD"]); return y + 80

def s_cover(c, P, s):
    y = kicker(c, P, 520, s.get("kicker", ""))
    size, ls = fit(c, s["title"], 104, CW, 5, True, 64)
    for l in ls: y += size * 1.12 if l is not ls[0] else size * 1.0; text(c, M, y, l, size, P["INK"])
    if s.get("sub"):
        y += 90; size2, l2 = fit(c, s["sub"], 40, CW, 3, False, 28)
        for l in l2: text(c, M, y, l, size2, P["SOFT"], False); y += size2 * 1.35
    if y > BOT: raise Overflow("cover too tall")
def s_points(c, P, s):
    y = kicker(c, P, 360, s.get("kicker", ""))
    size, ls = fit(c, s["title"], 76, CW, 3, True, 44)
    for l in ls: y += size * 1.15; text(c, M, y, l, size, P["INK"])
    y += 50; items = s["items"]; avail = BOT - y; gap = 28
    hs = []
    for head, body in items:
        hl = wrap(c, head, 40, CW-130, True); bl = wrap(c, body, 32, CW-130, False) if body else []
        hs.append((hl, bl, 50 + len(hl)*52 + len(bl)*44))
    tot = sum(h for _, _, h in hs) + gap*(len(items)-1)
    if tot > avail: raise Overflow(f"points: need {tot:.0f}px, have {avail:.0f}px ({len(items)} items)")
    for k, (hl, bl, h) in enumerate(hs):
        rr(c, M, y, CW, h, 22, P["CARD"], P["BORDER"])
        rr(c, M+24, y+h/2-26, 52, 52, 26, P["ACC"] if P is LIGHT else P["GOLD"]); text(c, M+50, y+h/2+9, str(k+1), 26, P["ON"], True, "c")
        ty = y + 25 + 38
        for l in hl: text(c, M+100, ty, l, 40, P["INK"]); ty += 52
        for l in bl: text(c, M+100, ty-8, l, 32, P["SOFT"], False); ty += 44
        y += h + gap
    if s.get("note"): text(c, M, min(y+34, 1262), s["note"], 26, P["MUTED"], False)
def s_table(c, P, s):
    y = kicker(c, P, 360, s.get("kicker", ""))
    size, ls = fit(c, s["title"], 76, CW, 3, True, 44)
    for l in ls: y += size * 1.15; text(c, M, y, l, size, P["INK"])
    y += 50; rows = s["rows"]; gap = 26; lw = 300
    hs = []
    for left, right in rows:
        ll = wrap(c, left, 36, lw-40, True); rl = wrap(c, right, 33, CW-lw-40, False)
        hs.append((ll, rl, max(70+len(ll)*48, 70+len(rl)*44)))
    tot = sum(h for *_, h in hs) + gap*(len(rows)-1)
    if tot > BOT - y: raise Overflow(f"table: need {tot:.0f}px, have {BOT-y:.0f}px")
    for ll, rl, h in hs:
        rr(c, M, y, CW, h, 22, P["CARD"], P["BORDER"]); rr(c, M, y, lw, h, 22, P["ACC"] if P is LIGHT else P["GOLD"])
        ty = y + h/2 - (len(ll)*48)/2 + 36
        for l in ll: text(c, M+20, ty, l, 36, P["ON"]); ty += 48
        ty = y + h/2 - (len(rl)*44)/2 + 33
        for l in rl: text(c, M+lw+24, ty, l, 33, P["INK"], False); ty += 44
        y += h + gap
    if s.get("note"): text(c, M, min(y+30, 1262), s["note"], 26, P["MUTED"], False)
def s_stat(c, P, s):
    y = kicker(c, P, 420, s.get("kicker", ""))
    size, ls = fit(c, s["big"], 190, CW, 2, True, 90)
    for l in ls: y += size * 1.05; text(c, M, y, l, size, P["ACC"] if P is LIGHT else P["GOLD"])
    y += 40; size2, l2 = fit(c, s["title"], 64, CW, 3, True, 40)
    for l in l2: y += size2 * 1.2; text(c, M, y, l, size2, P["INK"])
    if s.get("sub"):
        y += 30; size3, l3 = fit(c, s["sub"], 36, CW, 3, False, 28)
        for l in l3: y += size3 * 1.4; text(c, M, y, l, size3, P["SOFT"], False)
    if s.get("note"): y += 60; text(c, M, y, s["note"], 26, P["MUTED"], False)
    if y > BOT + 40: raise Overflow("stat too tall")
def s_close(c, P, s):
    y = kicker(c, P, 440, "SAVE THIS")
    size, ls = fit(c, s["title"], 84, CW, 4, True, 52)
    for l in ls: y += size * 1.15; text(c, M, y, l, size, P["INK"])
    y += 60
    if s.get("cta"):
        sz, cl = fit(c, s["cta"], 36, CW-80, 3, True, 28); h = 40 + len(cl)*48
        rr(c, M, y, CW, h, 24, P["CARD"], P["GOLD"], 3)
        for k, l in enumerate(cl): text(c, M+40, y+20+36+k*48, l, sz, P["INK"])
        y += h + 40
    text(c, M, y+30, "Consultancy Before Compliance", 40, P["GOLD"]); y += 100
    text(c, M, y, "CA Jaideep  |  99842 89289  |  jaideepca.com", 28, P["SOFT"], False)
    if y > BOT + 60: raise Overflow("close too tall")
    return

TYPES = dict(cover=s_cover, points=s_points, table=s_table, stat=s_stat, close=s_close)
DARK_TYPES = {"cover", "close"}
def draw(s, i, n, dated_all):
    surf = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(surf)
    P = DARK if s["type"] in DARK_TYPES else LIGHT
    base(c, P, n, i, s.get("dated", dated_all) or s["type"] == "table")
    TYPES[s["type"]](c, P, s); surf.flush(); return surf
def to_pil(surf):
    from PIL import Image
    return Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def main():
    spec = json.load(open(sys.argv[1])); sl = spec["slides"]; n = len(sl)
    if spec["kind"] == "carousel" and not (2 <= n <= 10): raise SystemExit("carousel needs 2 to 10 slides")
    if spec["kind"] == "post" and n != 1: raise SystemExit("a post is exactly one slide")
    for s in sl:
        if s["type"] not in TYPES: raise SystemExit(f"unknown slide type {s['type']}")
    if sl[-1]["type"] != "close" and spec["kind"] == "carousel": raise SystemExit("last carousel slide must be type close")
    imgs = []
    for i, s in enumerate(sl):
        try: imgs.append(to_pil(draw(s, i, n, spec.get("dated", False))))
        except Overflow as e: raise SystemExit(f"OVERFLOW on slide {i+1}: {e}")
    if sys.argv[2] == "--preview":
        from PIL import Image
        cols = min(n, 5); rows = (n + cols - 1) // cols; tw, th = 300, 375
        sh = Image.new("RGB", (cols*tw, rows*th), "white")
        for i, im in enumerate(imgs): sh.paste(im.resize((tw, th)), ((i % cols)*tw, (i//cols)*th))
        sh.save("preview_post.jpg", quality=90); print("wrote preview_post.jpg", n, "slides")
    else:
        os.makedirs(sys.argv[2], exist_ok=True)
        for i, im in enumerate(imgs): im.save(os.path.join(sys.argv[2], f"slide-{i+1}.jpg"), quality=92)
        print("wrote", n, "slides to", sys.argv[2])
if __name__ == "__main__": main()
