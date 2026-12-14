"""Fraction pictures for Grade 3 Module 5: strips, circles, grids, hexagons, number lines, number bonds."""
import math

from reportlab.lib.colors import HexColor, black, white

SHADE = HexColor("#BDBDBD")
LIGHT = HexColor("#F2F2F2")
GUIDE = HexColor("#9A9A9A")


def _poly(c, pts, fill=None, lw=1.5, dash=False):
    p = c.beginPath()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    if dash:
        c.setDash(4, 3)
    c.setLineWidth(lw)
    if fill is not None:
        c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0)
    c.setFillColor(black)
    c.setLineWidth(1)
    c.setDash()


def sfrac(c, x, y, num, den, size=14, bold=True):
    """Stacked fraction centered at x; y is the fraction bar. '' -> blank box. Returns half width."""
    font = "Sans-Bold" if bold else "Sans"
    w = max(c.stringWidth(str(num) or "00", font, size), c.stringWidth(str(den) or "00", font, size)) + 6
    c.setLineWidth(1.2)
    c.line(x - w / 2, y, x + w / 2, y)
    c.setLineWidth(1)
    c.setFont(font, size)
    for val, yy in ((num, y + 4), (den, y - size - 1)):
        if val == "":
            c.setStrokeColor(GUIDE)
            c.rect(x - w / 2 + 1, yy - 2, w - 2, size + 2)
            c.setStrokeColor(black)
        else:
            c.drawCentredString(x, yy, str(val))
    return w / 2


def eq(c, x, y, items, size=16):
    """Equation with stacked fractions. items: str (text; '___' = blank line) or (num, den) tuples.
    y is the text baseline; fractions are centered on it. Returns end x."""
    for it in items:
        if isinstance(it, tuple):
            hw = sfrac(c, x + 12, y + size * 0.3, it[0], it[1], size=size - 2)
            x += 2 * hw + 10
        else:
            for k, chunk in enumerate(it.split("___")):
                if k:
                    c.setLineWidth(1.5)
                    c.line(x + 2, y - 4, x + 44, y - 4)
                    c.setLineWidth(1)
                    x += 50
                c.setFont("Sans-Bold", size)
                c.drawString(x, y, chunk)
                x += c.stringWidth(chunk, "Sans-Bold", size)
    return x


def strip(c, x, y, w, h, n, shaded=(), labels=None, guides=False, lw=1.5, widths=None, dash_lines=False):
    """Fraction strip, top-left (x, y). shaded: part indexes. labels: 'unit' -> 1/n in each part.
    guides: light dashed lines only (student traces). widths: unequal part widths (fractions of w)."""
    ws = widths or [1 / n] * n
    xx = x
    for k, f in enumerate(ws):
        pw = f * w
        if k in shaded:
            c.setFillColor(SHADE)
            c.rect(xx, y - h, pw, h, stroke=0, fill=1)
            c.setFillColor(black)
        if k and not guides:
            if dash_lines:
                c.setDash(3, 3)
            c.line(xx, y, xx, y - h)
            c.setDash()
        elif k and guides:
            c.setStrokeColor(GUIDE)
            c.setDash(2, 3)
            c.line(xx, y, xx, y - h)
            c.setDash()
            c.setStrokeColor(black)
        if labels == "unit":
            sfrac(c, xx + pw / 2, y - h / 2 + 1, 1, n, size=10 if pw < 30 else 12, bold=False)
        xx += pw
    c.setLineWidth(lw)
    c.rect(x, y - h, w, h)
    c.setLineWidth(1)
    return y - h


def circle(c, cx, cy, r, n, shaded=(), start=90, guides=False):
    """Circle cut into n equal sectors (n=1: whole)."""
    for k in range(n):
        if k in shaded:
            c.setFillColor(SHADE)
            p = c.beginPath()
            p.moveTo(cx, cy)
            p.arcTo(cx - r, cy - r, cx + r, cy + r, start - (k + 1) * 360 / n, 360 / n)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
            c.setFillColor(black)
    if n > 1:
        if guides:
            c.setStrokeColor(GUIDE)
            c.setDash(2, 3)
        for k in range(n):
            a = math.radians(start - k * 360 / n)
            c.line(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a))
        c.setDash()
        c.setStrokeColor(black)
    c.setLineWidth(1.5)
    c.circle(cx, cy, r)
    c.setLineWidth(1)


def rgrid(c, x, y, cols, rows, cell, shaded=(), cw=None):
    """Grid of equal parts, top-left (x, y); shaded = indexes (row-major)."""
    cw = cw or cell
    for j in range(rows):
        for i in range(cols):
            k = j * cols + i
            c.setFillColor(SHADE if k in shaded else white)
            c.rect(x + i * cw, y - (j + 1) * cell, cw, cell, stroke=1, fill=1)
    c.setFillColor(black)
    c.setLineWidth(1.5)
    c.rect(x, y - rows * cell, cols * cw, rows * cell)
    c.setLineWidth(1)
    return y - rows * cell


def cells(c, x, y, cell, coords, shaded=()):
    """Free shape made of unit squares: coords = [(col, row)] from top-left."""
    for k, (i, j) in enumerate(coords):
        c.setFillColor(SHADE if k in shaded else white)
        c.setLineWidth(1.3)
        c.rect(x + i * cell, y - (j + 1) * cell, cell, cell, stroke=1, fill=1)
    c.setFillColor(black)
    c.setLineWidth(1)


def x_square(c, x, y, s, shaded=()):
    """Square cut by both diagonals into 4 triangles: 0 top, 1 right, 2 bottom, 3 left."""
    tl, tr, br, bl, m = (x, y), (x + s, y), (x + s, y - s), (x, y - s), (x + s / 2, y - s / 2)
    tris = [(tl, tr, m), (tr, br, m), (br, bl, m), (bl, tl, m)]
    for k, t in enumerate(tris):
        _poly(c, t, SHADE if k in shaded else white, lw=1.2)
    c.setLineWidth(1.8)
    c.rect(x, y - s, s, s)
    c.setLineWidth(1)


def hexagon(c, cx, cy, r, mode="tri6", shaded=(), guides=False):
    """Regular hexagon (flat top). mode tri6 = 6 triangles, rh3 = 3 rhombi, tri2 = 2 trapezoids, whole."""
    v = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (0, 60, 120, 180, 240, 300)]
    m = (cx, cy)
    if mode == "tri6":
        parts = [(m, v[k], v[(k + 1) % 6]) for k in (1, 0, 5, 4, 3, 2)]
    elif mode == "rh3":
        parts = [(m, v[0], v[1], v[2]), (m, v[2], v[3], v[4]), (m, v[4], v[5], v[0])]
    elif mode == "tri2":
        parts = [(v[0], v[1], v[2], v[3]), (v[3], v[4], v[5], v[0])]
    else:
        parts = [tuple(v)]
    for k, pts in enumerate(parts):
        if guides:
            _poly(c, pts, LIGHT if k in shaded else None, lw=0.8, dash=True)
        else:
            _poly(c, pts, SHADE if k in shaded else white, lw=1.2)
    _poly(c, v, None, lw=1.8)


def tri_row(c, x, y, s, n, shaded=()):
    """Row of n alternating triangles (up first), side s, base on y."""
    h = s * 0.866
    k = 0
    for i in range(n):
        if i % 2 == 0:
            b = x + (i // 2) * s
            pts = [(b, y), (b + s, y), (b + s / 2, y + h)]
        else:
            b = x + (i // 2) * s + s / 2
            pts = [(b, y + h), (b + s, y + h), (b + s / 2, y)]
        _poly(c, pts, SHADE if i in shaded else white, lw=1.2)


def tri_down_row(c, x, y, s, n, shaded=()):
    """Trapezoid of n triangles, starting with a down triangle (top edge at y)."""
    h = s * 0.866
    for i in range(n):
        if i % 2 == 0:
            b = x + (i // 2) * s
            pts = [(b, y), (b + s, y), (b + s / 2, y - h)]
        else:
            b = x + (i // 2) * s + s / 2
            pts = [(b, y - h), (b + s, y - h), (b + s / 2, y)]
        _poly(c, pts, SHADE if i in shaded else white, lw=1.2)


def big_tri9(c, x, y, s, shaded=(0,)):
    """Upside-down triangle (top edge at y, width s) cut into 9 small triangles."""
    A, B, C = (x, y), (x + s, y), (x + s / 2, y - s * 0.866)

    def P(i, j):
        return (A[0] + i / 3 * (B[0] - A[0]) + j / 3 * (C[0] - A[0]), A[1] + i / 3 * (B[1] - A[1]) + j / 3 * (C[1] - A[1]))
    tris = []
    for i in range(3):
        for j in range(3 - i):
            tris.append((P(i, j), P(i + 1, j), P(i, j + 1)))
    for i in range(2):
        for j in range(2 - i):
            tris.append((P(i + 1, j), P(i, j + 1), P(i + 1, j + 1)))
    order = [6, 0, 1, 2, 3, 4, 5, 7, 8]  # index 6 = small up-pointing triangle near the top middle
    for k, t in enumerate(tris):
        _poly(c, t, SHADE if order.index(k) in shaded else white, lw=1.1)


def numline(c, x, y, w, n, labels, size=13, box=True):
    """Number line 0..1 cut into n parts. labels: {index: 'a/b' or None(blank box) or ''(nothing)}."""
    c.setLineWidth(1.8)
    c.line(x - 14, y, x + w + 14, y)
    c.line(x - 14, y, x - 6, y + 5)
    c.line(x - 14, y, x - 6, y - 5)
    c.line(x + w + 14, y, x + w + 6, y + 5)
    c.line(x + w + 14, y, x + w + 6, y - 5)
    c.setLineWidth(1)
    for k in range(n + 1):
        px = x + k * w / n
        c.setLineWidth(1.5)
        c.line(px, y - 8, px, y + 8)
        c.setLineWidth(1)
        lab = labels.get(k, "")
        if k == 0:
            c.setFont("Sans-Bold", size + 1)
            c.drawCentredString(px, y - 26, "0")
        elif k == n:
            c.setFont("Sans-Bold", size + 1)
            c.drawCentredString(px, y - 26, "1")
        elif lab is None:
            sfrac(c, px, y - 26, "", "", size=size - 1)
        elif lab:
            a, b = lab.split("/")
            sfrac(c, px, y - 22, a, b, size=size - 1)


def bond(c, x, y, whole, parts, r=17, spread=None, size=12):
    """Number bond: whole circle on top at (x, y), parts below. Labels: '1', 'a/b', or '' (blank)."""
    n = len(parts)
    spread = spread or max(44, r * 2.4)
    py = y - 62
    for k, lab in enumerate(parts):
        px = x + (k - (n - 1) / 2) * spread
        c.line(x, y - r, px, py + r)
    for (cx, cy, lab) in [(x, y, whole)] + [(x + (k - (n - 1) / 2) * spread, py, lab) for k, lab in enumerate(parts)]:
        c.setFillColor(white)
        c.setLineWidth(1.5)
        c.circle(cx, cy, r, stroke=1, fill=1)
        c.setLineWidth(1)
        c.setFillColor(black)
        if "/" in lab:
            a, b = lab.split("/")
            sfrac(c, cx, cy - 1, a, b, size=size - 1)
        elif lab:
            c.setFont("Sans-Bold", size + 2)
            c.drawCentredString(cx, cy - 5, lab)
    return py - r


def beaker(c, x, y, w, h, level=0.0, ticks=0, label=None):
    """Beaker outline, top-left (x, y). level = fraction filled up to the fill line; ticks = guide marks."""
    fill_top = y - 12
    inner = fill_top - (y - h)
    if level:
        c.setFillColor(SHADE)
        c.rect(x + 2, y - h + 2, w - 4, inner * level - 2, stroke=0, fill=1)
        c.setFillColor(black)
    c.setLineWidth(1.8)
    c.line(x, y + 4, x, y - h)
    c.line(x, y - h, x + w, y - h)
    c.line(x + w, y - h, x + w, y + 4)
    c.line(x - 6, y + 4, x, y + 4)
    c.line(x + w, y + 4, x + w + 6, y + 4)
    c.setLineWidth(1)
    c.line(x, fill_top, x + 14, fill_top)
    if ticks:
        c.setStrokeColor(GUIDE)
        c.setDash(3, 3)
        for k in range(1, ticks):
            yy = y - h + inner * k / ticks
            c.line(x + 2, yy, x + w - 2, yy)
        c.setDash()
        c.setStrokeColor(black)
    if label:
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(x + w / 2, y - h - 18, label)


def rhombus(c, cx, cy, ang, L, shaded=False):
    """Thin rhombus with one corner at (cx, cy), pointing at angle ang (degrees)."""
    a = math.radians(ang)
    tip = (cx + L * math.cos(a), cy + L * math.sin(a))
    side = L * 0.58
    l = (cx + side * math.cos(a + 0.52), cy + side * math.sin(a + 0.52))
    r = (cx + side * math.cos(a - 0.52), cy + side * math.sin(a - 0.52))
    _poly(c, [(cx, cy), r, tip, l], SHADE if shaded else white, lw=1.2)
