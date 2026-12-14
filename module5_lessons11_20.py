"""Grade 3 Module 5, Lessons 11-20: MODIFIED and SIMPLIFIED (same rules as module5_lessons1_10.py).

Run: python3 module5_lessons11_20.py -> G3_M5_L11-20_Modified.pdf, G3_M5_L11-20_Simplified.pdf
"""
from reportlab.lib.colors import black, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

import module5_lessons1_10 as m5
from build_module2 import MARGIN, W, rich_line
from fraction_kit import GUIDE, LIGHT, SHADE, _poly, bond, circle, eq, hexagon, numline, rgrid, sfrac, strip, x_square
from modified_test_kit import SOFT
from module4_lessons1_8 import M, do, fr, frames, q, rule, rwd
from test_builder import fill

S = m5.S
top = m5.top
draw_box = m5.draw_box
rect_guides = m5.rect_guides
exit_simplified = m5.exit_simplified

m5.OBJ.update({
    11: "Solve problems involving partitioning an object or set of objects.",
    12: "Compare unit fractions by reasoning about their size using fraction strips.",
    13: "Compare unit fractions with different-sized models representing the whole.",
    14: "Specify the corresponding whole when presented with one equal part.",
    15: "Identify a shaded fractional part in different ways depending on the whole.",
    16: "Place fractions on a number line with endpoints 0 and 1.",
    17: "Represent halves, fourths, and eighths as distances from zero on a number line.",
    18: "Determine the corresponding fractions given a point on a number line.",
    19: "Find fractions at points on vertical and horizontal number lines.",
    20: "Compare fractions and whole numbers on the number line by their distance from 0.",
})
m5.LC.update({
    11: ([238, 145], [452, 127], (2, 4), (3, 3), (6, 2), (9, 3)),
    12: ([364, 258], [721, 346], (4, 2), (5, 2), (8, 2), (10, 5)),
    13: ([197, 325], [630, 418], (2, 7), (4, 4), (14, 2), (16, 4)),
    14: ([456, 277], [815, 269], (3, 5), (2, 6), (15, 3), (12, 6)),
    15: ([289, 346], [902, 578], (4, 3), (5, 4), (20, 4), (18, 6)),
    16: ([517, 286], [743, 195], (3, 8), (2, 9), (24, 4), (18, 2)),
    17: ([638, 187], [560, 274], (4, 6), (3, 7), (21, 3), (24, 6)),
    18: ([375, 459], [832, 567], (5, 5), (4, 7), (28, 4), (35, 5)),
    19: ([266, 578], [914, 638], (6, 3), (3, 9), (27, 3), (30, 6)),
    20: ([489, 337], [805, 579], (4, 8), (5, 6), (32, 4), (36, 6)),
})
bottom = m5.bottom
_eq = eq


def eq(c, x, y, items, size=16):
    """eq() that shrinks itself so it never runs past the right margin."""
    import io
    from reportlab.pdfgen.canvas import Canvas
    while size > 9:
        end = _eq(Canvas(io.BytesIO()), x, y, items, size=size)
        if end <= W - MARGIN:
            break
        size -= 0.5
    return _eq(c, x, y, items, size=size)


# ------------------------------------------------------------------ helpers

def balls(c, x, y, n, r=14, gap=36, fill_=white, ring=False):
    for k in range(n):
        c.setFillColor(fill_)
        c.circle(x + r + k * gap, y - r, r, stroke=1, fill=1)
        if ring:
            c.setFillColor(white)
            c.circle(x + r + k * gap, y - r, r * 0.35, stroke=1, fill=1)
    c.setFillColor(black)


def groups(c, x, y, g, per, r=10, gap=26, labels=None):
    """g rings each holding per circles. Returns bottom y."""
    gw = per * gap + 12
    for i in range(g):
        gx = x + i * (gw + 14)
        c.setStrokeColor(SOFT)
        c.roundRect(gx, y - 2 * r - 14, gw, 2 * r + 14, 10)
        c.setStrokeColor(black)
        for k in range(per):
            c.circle(gx + 6 + r + k * gap, y - r - 7, r)
        if labels:
            c.setFont("Sans", 10)
            c.drawCentredString(gx + gw / 2, y - 2 * r - 28, labels[i])
    return y - 2 * r - 30


def cmp(c, x, y, left, right, size=15, circ=True, given=None):
    """left (circle) right; left/right are text or (num, den)."""
    x = eq(c, x, y, [left] if isinstance(left, tuple) else [left + "  "], size=size)
    c.circle(x + 14, y + 5, 13)
    if given:
        c.setFont("Sans-Bold", 14)
        c.drawCentredString(x + 14, y, given)
    eq(c, x + 36, y, [right] if isinstance(right, tuple) else [right], size=size)


def gline(c, x, y, w, n, above=None, below=None, dots=(), ends=True, size=12):
    """Horizontal number line in n parts. above: {i: letter}; below: {i: 'a/b' | None(box) | text}."""
    above, below = above or {}, below or {}
    c.setLineWidth(1.6)
    c.line(x - 14, y, x + w + 14, y)
    for d in (-1, 1):
        ex = x - 14 if d < 0 else x + w + 14
        c.line(ex, y, ex - d * 7, y + 4)
        c.line(ex, y, ex - d * 7, y - 4)
    c.setLineWidth(1)
    for i in range(n + 1):
        px = x + i * w / n
        c.line(px, y - 7, px, y + 7)
        if i in dots:
            c.circle(px, y, 4, fill=1)
        if i in above:
            c.setFont("Sans-Bold", 13)
            c.drawCentredString(px, y + 14, above[i])
        lab = below.get(i, ("0" if i == 0 else "1" if i == n else "") if ends else "")
        if lab is None:
            sfrac(c, px, y - 26, "", "", size=size)
        elif "/" in str(lab):
            a, b = lab.split("/")
            sfrac(c, px, y - 22, a, b, size=size)
        elif lab:
            c.setFont("Sans-Bold", size + 1)
            c.drawCentredString(px, y - 24, lab)


def vline(c, x, y, h, n, right=None, left=None, dots=()):
    """Vertical number line, 0 at bottom (y is the top). right/left: {i: text or 'a/b'}."""
    right, left = right or {}, left or {}
    c.setLineWidth(1.6)
    c.line(x, y + 12, x, y - h - 12)
    c.line(x, y + 12, x - 4, y + 5)
    c.line(x, y + 12, x + 4, y + 5)
    c.line(x, y - h - 12, x - 4, y - h - 5)
    c.line(x, y - h - 12, x + 4, y - h - 5)
    c.setLineWidth(1)
    for i in range(n + 1):
        py = y - h + i * h / n
        c.line(x - 7, py, x + 7, py)
        if i in dots:
            c.circle(x, py, 4, fill=1)
        for side, d in ((right, 1), (left, -1)):
            if i in side:
                v = side[i]
                if v is None:
                    sfrac(c, x + d * 24, py, "", "", size=11)
                elif "/" in v:
                    a, b = v.split("/")
                    sfrac(c, x + d * 22, py, a, b, size=11)
                else:
                    c.setFont("Sans-Bold", 12)
                    (c.drawString if d > 0 else c.drawRightString)(x + d * 12, py - 4, v)


def hl(c, x0, x1, y):
    """Highlight a distance on a number line."""
    c.setStrokeColor(SHADE)
    c.setLineWidth(6)
    c.line(x0, y, x1, y)
    c.setLineWidth(1)
    c.setStrokeColor(black)


# ================================================================== LESSON 11

def p71(c):
    y = top(c, "Lesson 11 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "a.", ["You have *4* lemons to share equally among *4* people.", "How many lemons will each person receive?"])
    if S():
        groups(c, MARGIN + 30, y - 4, 4, 1, labels=["person 1", "person 2", "person 3", "person 4"])
        fr(c, MARGIN + 330, y - 22, "4 ÷ 4 = ___ lemon", bw=40)
    else:
        balls(c, MARGIN + 30, y - 4, 4, fill_=LIGHT)
        fr(c, MARGIN + 220, y - 22, "4 ÷ 4 = ___ lemon(s) each", bw=40)
    y -= 100
    y = rule(c, y)
    y = q(c, y, "b.", ["I bought *8* lemons. I share them equally among my *3* friends and me.",
                       "How many lemons will we each receive?"])
    if S():
        groups(c, MARGIN + 10, y - 4, 4, 2, labels=["me", "friend", "friend", "friend"])
        fr(c, MARGIN + 30, y - 80, "3 friends + me = 4 people.   8 ÷ 4 = ___ lemons each", bw=40)
    else:
        balls(c, MARGIN + 30, y - 4, 8, fill_=LIGHT)
        frames(c, MARGIN + 30, y - 60, ["3 friends + me = ___ people", "8 ÷ ___ = ___ lemons each"], bw=40)
    bottom(c, 11, 71)


def p73(c):
    y = top(c, "Lesson 11 Problem Set")
    y = q(c, y, "1.", ["Share *4* oranges equally among *4* people."])
    if S():
        groups(c, MARGIN + 30, y - 2, 4, 1)
    else:
        balls(c, MARGIN + 40, y - 2, 4)
    y -= 58
    y = frames(c, MARGIN + 26, y, ["b. Each person will receive ___ orange(s).",
                                   "c. If the whole is 4 oranges, 1 orange is  1/___  of the whole."], bw=46)
    y = rule(c, y + 6)
    y = q(c, y, "2.", ["Share *8* oranges equally among *4* people."])
    if S():
        groups(c, MARGIN + 10, y - 2, 4, 2, r=9, gap=22)
    else:
        balls(c, MARGIN + 40, y - 2, 8, r=12, gap=30)
    y -= 58
    y = frames(c, MARGIN + 26, y, ["b. Each person will receive ___ oranges.",
                                   "c. Each orange is  1/___  of the whole.",
                                   "d. Each person will receive  ___/8  of the bag of oranges."], bw=46)
    y = rule(c, y + 6)
    y = q(c, y, "3.", ["Share *1* orange equally among *4* people."])
    circle(c, MARGIN + 80, y - 44, 38, 4 if S() else 1, guides=S())
    frames(c, MARGIN + 150, y - 20, ["a. What is the whole?  ___" if not S() else "a. The whole is  1  ___ .",
                                   "b. Each person receives  1/___  of the orange."], bw=70)
    bottom(c, 11, 73)


def p74(c):
    y = top(c, "Lesson 11 Problem Set")
    y = q(c, y, "4.", ["Sarah and Vincent equally shared *4* donuts."])
    if S():
        groups(c, MARGIN + 30, y - 2, 2, 2, labels=["Sarah", "Vincent"])
    else:
        balls(c, MARGIN + 40, y - 2, 4, fill_=SHADE, ring=True)
    y -= 72 if S() else 56
    y = frames(c, MARGIN + 26, y, ["a. Fraction of the donuts each got:  ___/4  =  1/___",
                                   "b. Donuts each got:  4 ÷ 2 = ___"], bw=40)
    y = rule(c, y + 6)
    y = q(c, y, "5.", ["Sarah and Vincent equally shared *1* donut. What fraction of the donut did they each get?"])
    if S():
        circle(c, MARGIN + 70, y - 30, 28, 2, guides=True)
    else:
        balls(c, MARGIN + 42, y - 2, 1, r=28, fill_=SHADE, ring=True)
    fr(c, MARGIN + 140, y - 34, "Each got  1/___  of the donut.", bw=40)
    y -= 80
    y = rule(c, y)
    y = q(c, y, "6.", ["Grandma baked *6* cupcakes for her *3* grandchildren to share equally."])
    if S():
        groups(c, MARGIN + 20, y - 2, 3, 2)
        y -= 58
    else:
        draw_box(c, MARGIN + 26, y - 2, 300, 50, "Draw a picture to solve.")
        y -= 66
    y = frames(c, MARGIN + 26, y, ["a. Fraction of the cupcakes each got:  ___/6  =  1/___",
                                   "b. Cupcakes each got:  6 ÷ 3 = ___"], bw=40)
    y = rule(c, y + 6)
    y = q(c, y, "7.", ["Grandma baked *1* cake for her *8* grandchildren to share equally.",
                       "What fraction of the cake did each grandchild get?"])
    if S():
        strip(c, MARGIN + 30, y - 2, 240, 34, 8, guides=True)
    else:
        draw_box(c, MARGIN + 26, y - 2, 240, 50)
    fr(c, MARGIN + 300, y - 24, "Each got  1/___ .", bw=40)
    bottom(c, 11, 74)


def p75_mod(c):
    y = top(c, "Lesson 11 Exit Ticket")
    y = q(c, y, "1.", ["Share a pack of *6* stickers equally among *2* people."])
    for k in range(6):
        c.roundRect(MARGIN + 40 + (k % 3) * 46, y - 4 - (k // 3) * 46 - 40, 40, 40, 8)
    y -= 110
    y = frames(c, MARGIN + 26, y, ["b. Each person will receive ___ stickers.", "c. Each sticker is  ___  of the whole pack.",
                                   "d. Each person will receive  ___  of the pack."], bw=60)
    y = rule(c, y + 6)
    y = q(c, y, "2.", ["Share *1* block of clay equally among *4* people."])
    c.rect(MARGIN + 40, y - 70, 140, 64)
    fr(c, MARGIN + 220, y - 40, "b. Each person receives  ___ .", bw=60)
    bottom(c, 11, 75)


def p75_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Share *1* block of clay equally among *4* people."])
        rect_guides(c, MARGIN + 40, y - 4, 160, 56, cols=4)
        fr(c, MARGIN + 240, y - 34, "Each gets  1/___ .", bw=40)
        return y - 84
    exit_simplified(c, 11, 75, lesson)


# ================================================================== LESSON 12

def p77(c):
    y = top(c, "Lesson 12 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Sarah divides each batch of soup equally into *thirds*. Each family gets *1 third*",
                     "of a batch. She makes enough for *5* families. How much soup does she give away?",
                     "Write your answer in batches."])
    if S():
        for b in range(2):
            strip(c, MARGIN + 40 + b * 230, y - 6, 210, 46, 3, shaded=(0, 1, 2) if b == 0 else (0, 1), labels="unit")
            c.setFont("Sans", 11)
            c.drawCentredString(MARGIN + 145 + b * 230, y - 66, f"batch {b + 1}")
        y -= 100
        frames(c, MARGIN + 30, y, ["5 families × 1 third = ___ thirds of a batch", "Extension: ___ third is left for Sarah."],
               bw=40)
    else:
        draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 140)
        y -= 170
        frames(c, MARGIN + 30, y, ["Sarah gives away ___ thirds of a batch.", "Extension: ___ is left over for Sarah."],
               bw=60)
    bottom(c, 12, 77)


STRIPS12 = [2, 4, 8, 3, 6]
CMP12 = [("a.", (1, 2), (1, 4)), ("b.", (1, 6), (1, 2)), ("c.", (1, 3), (1, 2)), ("d.", (1, 3), (1, 6)),
         ("e.", (1, 8), (1, 6)), ("f.", (1, 8), (1, 4)), ("g.", (1, 2), (1, 8)), ("h.", "9 eighths", "2 halves")]


def p79(c):
    y = top(c, "Lesson 12 Problem Set")
    y = q(c, y, "1.", ["Each fraction strip is 1 whole. All strips are equal in length.",
                       "Color *1* fractional unit in each strip."])
    for k, n in enumerate(STRIPS12):
        yy = y - 4 - k * 38
        sfrac(c, MARGIN + 30, yy - 14, 1, n, size=12)
        strip(c, MARGIN + 60, yy, 380, 28, n, labels="unit" if S() else None)
    y -= 4 + 5 * 38 + 10
    y = rule(c, y)
    y = q(c, y, "2.", ["Compare with your strips. Circle *less than* or *greater than*."])
    if S():
        rich_line(c, MARGIN + 26, y, [("Look at strip 1 above. Bigger bottom number → smaller piece.", False)], 12)
        y -= 20
    for k, (lab, a, b) in enumerate(CMP12):
        x = MARGIN + (k % 2) * 260
        yy = y - (k // 2) * 54
        rich_line(c, x, yy - 4, [(lab, True)], 13)
        xx = eq(c, x + 22, yy - 4, [a if isinstance(a, tuple) else a, "  is"], size=13)
        c.setFont("Sans", 11.5)
        c.drawString(xx + 6, yy + 8, "less than")
        c.drawString(xx + 6, yy - 14, "greater than")
        eq(c, xx + 84, yy - 4, [b], size=13)
    bottom(c, 12, 79)


def p80(c):
    y = top(c, "Lesson 12 Problem Set")
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Lily needs ", ("1", "3"), " cup of oil and ", ("1", "4"), " cup of water. Will she use more oil or water?"],
       size=13)
    y -= 26
    if S():
        strip(c, MARGIN + 80, y - 4, 300, 30, 3, shaded=(0,), labels="unit")
        strip(c, MARGIN + 80, y - 40, 300, 30, 4, shaded=(0,), labels="unit")
        c.setFont("Sans-Bold", 12)
        c.drawRightString(MARGIN + 70, y - 24, "oil")
        c.drawRightString(MARGIN + 70, y - 60, "water")
        fr(c, MARGIN + 30, y - 98, "Lily uses more  ___ .", bw=80)
    else:
        draw_box(c, MARGIN + 30, y - 4, 330, 70)
        fr(c, MARGIN + 30, y - 98, "Lily uses more ___ because ___", bw=80)
    y -= 124
    y = rule(c, y)
    y = q(c, y, "4.", ["Use >, <, or = to compare."])
    items = [("a.", "1 third", "1 fifth"), ("b.", "1 seventh", "1 fourth"), ("c.", "1 sixth", (1, 6)),
             ("d.", "1 tenth", (1, 12)), ("e.", (1, 16), "1 eleventh"), ("f.", "1 whole", "2 halves")]
    for k, (lab, a, b) in enumerate(items):
        x = MARGIN + (k % 2) * 260
        yy = y - (k // 2) * 40
        rich_line(c, x, yy, [(lab, True)], 13)
        cmp(c, x + 22, yy, a, b, size=13)
    y -= 130
    rich_line(c, MARGIN, y, [("g. Extension:", True)], 13)
    x = MARGIN + 110
    for k, it in enumerate([(1, 8), "1 eighth", (1, 6), (1, 3), "2 halves", "1 whole"]):
        x = eq(c, x, y, [it], size=12)
        if k < 5:
            c.circle(x + 13, y + 4, 10)
            x += 30
    y -= 40
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("5.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Eric says ", ("1", "6"), " is greater than ", ("1", "5"), " because 6 > 5. Do you agree? Why?"], size=13)
    y -= 34
    if S():
        strip(c, MARGIN + 60, y - 4, 300, 28, 5, shaded=(0,), labels="unit")
        strip(c, MARGIN + 60, y - 38, 300, 28, 6, shaded=(0,), labels="unit")
        frames(c, MARGIN + 30, y - 84, ["I  agree / disagree.", "More parts → each part is  ___ ."], bw=80)
    else:
        frames(c, MARGIN + 30, y - 6, ["I ___ with Eric.", "When the number of parts gets larger, each part gets ___ ."],
               bw=80)
    bottom(c, 12, 80)


def p81_mod(c):
    y = top(c, "Lesson 12 Exit Ticket")
    y = q(c, y, "1.", ["Color 1 fractional unit in each strip. Circle the largest fraction.",
                       "Draw a star to the right of the smallest fraction."])
    for k, n in enumerate((4, 3, 2)):
        yy = y - 4 - k * 44
        sfrac(c, MARGIN + 30, yy - 16, 1, n, size=12)
        strip(c, MARGIN + 60, yy, 340, 32, n)
    y -= 160
    y = rule(c, y)
    y = q(c, y, "2.", ["Use >, <, or = to compare."])
    for k, (lab, a, b) in enumerate((("a.", "1 eighth", "1 tenth"), ("b.", "1 whole", "5 fifths"), ("c.", (1, 7), (1, 6)))):
        rich_line(c, MARGIN + 10, y - k * 44, [(lab, True)], 13)
        cmp(c, MARGIN + 40, y - k * 44, a, b)
    bottom(c, 12, 81)


def p81_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Use > or < to compare. Fewer parts → bigger pieces."])
        strip(c, MARGIN + 40, y - 4, 260, 24, 8, shaded=(0,), labels="unit")
        strip(c, MARGIN + 40, y - 34, 260, 24, 10, shaded=(0,), labels="unit")
        cmp(c, MARGIN + 340, y - 30, "1 eighth", "1 tenth", size=13)
        return y - 80
    exit_simplified(c, 12, 81, lesson)


# ================================================================== LESSON 13

def p83(c):
    y = top(c, "Lesson 13 Application Problem")
    y = rwd(c, y)
    rich_line(c, MARGIN, y, [("Rachel, Silvia, and Lola got the same homework.", False)], 13.5)
    eq(c, MARGIN, y - 28, ["Rachel did ", ("1", "6"), ", Silvia did ", ("1", "2"), ", and Lola did ", ("1", "4"), " of it."], size=13.5)
    y = q(c, y - 54, "", ["Write the amounts from *least* to *greatest*. Draw a picture to prove it."])
    for k, (nm, n) in enumerate((("Rachel", 6), ("Silvia", 2), ("Lola", 4))):
        yy = y - 6 - k * 50
        c.setFont("Sans-Bold", 12)
        c.drawRightString(MARGIN + 80, yy - 22, nm)
        strip(c, MARGIN + 90, yy, 330, 34, n if S() else 1, shaded=(0,) if S() else (), labels="unit" if S() else None)
    y -= 170
    if S():
        eq(c, MARGIN + 30, y, ["least:  ", ("1", "6"), "  <  ", ("1", ""), "  <  ", ("1", ""), "  :greatest"], size=16)
    else:
        eq(c, MARGIN + 30, y, ["least:  ", ("", ""), "  <  ", ("", ""), "  <  ", ("", ""), "  :greatest"], size=16)
    bottom(c, 13, 83)


def cmp_row(c, x, y, w0, w1, w2, h, num, left, word, right, label=None):
    c.rect(x, y - h, w0, h)
    c.rect(x + w0, y - h, w1, h)
    c.rect(x + w0 + w1, y - h, w2, h)
    if num:
        c.setFont("Sans-Bold", 11)
        c.drawString(x + 4, y - 14, num)
    c.setFont("Sans", 12)
    c.drawCentredString(x + w0 + w1 / 2, y - h / 2 - 4, word)
    if left:
        left(c, x + 20, y - 14, w0 - 40, h - 28)
    if right:
        right(c, x + w0 + w1 + 20, y - 14, w2 - 40, h - 28)


def pic_strip(n, sh, rows=1, cols=None, given=False):
    def f(c, x, y, w, h):
        hh = min(h, 40)
        if rows == 1:
            strip(c, x + 10, y - (h - hh) / 2, min(w, 30 * n) - 10, hh, n, shaded=sh)
            if given:
                sfrac(c, x - 6, y - h / 2, 1, n, size=11)
        else:
            cw = min(28, (w - 20) / cols)
            rgrid(c, x + 20, y - 2, cols, rows, min(h / rows, 22), cw=cw, shaded=sh)
            if given:
                sfrac(c, x + 2, y - h / 2, 1, n, size=11)
    return f


def pic_x3(c, x, y, w, h):
    for k in range(3):
        x_square(c, x + 20 + k * 40, y - 6, 40, shaded=(2,) if k == 1 else ())


def pic_diamond8(c, x, y, w, h):
    cx, cy, r = x + w / 2, y - h / 2, 36
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    _poly(c, pts, None)
    c.line(cx, cy + r, cx, cy - r)
    c.line(cx - r, cy, cx + r, cy)
    c.line(cx - r / 2, cy + r / 2, cx + r / 2, cy - r / 2)
    c.line(cx - r / 2, cy - r / 2, cx + r / 2, cy + r / 2)
    _poly(c, [(cx, cy), (cx + r / 2, cy + r / 2), (cx + r, cy)], SHADE, lw=1)


def p85(c):
    y = top(c, "Lesson 13 Problem Set")
    y = q(c, y, "", ["Label the unit fraction. In each blank, draw and label the *same whole* with a shaded",
                     "unit fraction that makes the sentence true. (More than 1 answer can be right.)"])
    w0, w1, w2, h = 200, 110, W - 2 * MARGIN - 310, 86

    def sample_l(c, x, y, w, h):
        sfrac(c, x + 10, y - h / 2, 1, 4, size=15)
        circle(c, x + 90, y - h / 2, 28, 4, shaded=(0,))

    def sample_r(c, x, y, w, h):
        sfrac(c, x + 10, y - h / 2, 1, 2, size=15)
        circle(c, x + 90, y - h / 2, 28, 2, shaded=(0,), start=-90)
    cmp_row(c, MARGIN, y, w0, w1, w2, h, "Sample:", sample_l, "is less than", sample_r)
    y -= h
    rows = [("1.", pic_strip(3, (0,), given=S()), "is greater than", "1/3", "e.g. 1/4"),
            ("2.", pic_strip(5, (2,), given=S()), "is less than", "1/5", "e.g. 1/2"),
            ("3.", pic_strip(10, (6,), rows=2, cols=5, given=S()), "is greater than", "1/10", "e.g. 1/12"),
            ("4.", pic_x3, "is less than", "1/12", "e.g. 1/4")]
    for num, left, word, lab, hint in rows:
        cmp_row(c, MARGIN, y, w0, w1, w2, h, num, left, word, None)
        if S():
            c.setFont("Sans", 10)
            c.setFillColor(GUIDE)
            c.drawString(MARGIN + w0 + w1 + 10, y - h + 8, "Draw the same whole. Shade 1 part.")
            c.setFillColor(black)
        y -= h
    bottom(c, 13, 85)


def p86(c):
    y = top(c, "Lesson 13 Problem Set")
    w0, w1, w2, h = W - 2 * MARGIN - 310, 110, 200, 86
    for num, word, right in (("5.", "is greater than", pic_diamond8), ("6.", "is less than", pic_strip(10, (0,))),
                             ("7.", "is greater than", pic_strip(12, (5,), rows=3, cols=4))):
        cmp_row(c, MARGIN, y, w0, w1, w2, h, num, None, word, right)
        if S():
            c.setFont("Sans", 10)
            c.setFillColor(GUIDE)
            c.drawString(MARGIN + 10, y - h + 8, "Draw the same whole. Shade 1 part.")
            c.setFillColor(black)
        y -= h
    y -= 24
    y = q(c, y, "8.", ["Fill in the blank with a fraction to make the statement true. Draw a matching model."])
    bw = (W - 2 * MARGIN) / 4
    for k in range(4):
        c.rect(MARGIN + k * bw, y - 100, bw, 100)
    c.rect(MARGIN, y - 140, 2 * bw, 40)
    c.rect(MARGIN + 2 * bw, y - 140, 2 * bw, 40)
    strip(c, MARGIN + 30, y - 20, 60, 64, 4, shaded=(0,))
    _poly(c, [(MARGIN + 2 * bw + 30, y - 84), (MARGIN + 2 * bw + 60, y - 20), (MARGIN + 3 * bw - 20, y - 20),
              (MARGIN + 3 * bw - 20, y - 50), (MARGIN + 3 * bw - 50, y - 84)], None)
    _poly(c, [(MARGIN + 2 * bw + 30, y - 84), (MARGIN + 2 * bw + 60, y - 20), (MARGIN + 3 * bw - 20, y - 20)], SHADE, lw=1)
    eq(c, MARGIN + 30, y - 124, [("1", "4"), "  is less than  ", ("1" if S() else "", "")], size=13)
    eq(c, MARGIN + 2 * bw + 20, y - 124, [("1", "2"), "  is greater than  ", ("1" if S() else "", "")], size=13)
    bottom(c, 13, 86)


def p87(c):
    y = top(c, "Lesson 13 Problem Set")
    rich_line(c, MARGIN, y, [("9.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Robert ate ", ("1", "2"), " of a small pizza. Elizabeth ate ", ("1", "4"), " of a large pizza."], size=13)
    eq(c, MARGIN + 26, y - 30, ["Elizabeth says, \"My piece was larger, so ", ("1", "4"), " > ", ("1", "2"), ".\"  Do you agree?"], size=13)
    circle(c, MARGIN + 80, y - 90, 22, 2, shaded=(1,), start=90)
    circle(c, MARGIN + 170, y - 90, 44, 4, shaded=(0,))
    frames(c, MARGIN + 250, y - 70, ["I  agree / disagree.", "The wholes are  ___  sizes."] if S() else
           ["I ___ with Elizabeth because", "___"], bw=90)
    y -= 170
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("10.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Manny and Daniel each ate ", ("1", "2"), " of his candy bar. Manny says he ate more"], size=13)
    y = q(c, y - 26, "", ["because his half is longer. Do you agree with Manny? Why or why not?"])
    c.setFont("Sans", 11)
    c.drawString(MARGIN + 30, y - 4, "Manny's Candy Bar")
    _poly(c, [(MARGIN + 30, y - 40), (MARGIN + 60, y - 20), (MARGIN + 210, y - 20), (MARGIN + 180, y - 40)], None)
    _poly(c, [(MARGIN + 120, y - 40), (MARGIN + 130, y - 20), (MARGIN + 210, y - 20), (MARGIN + 180, y - 40)], SHADE, lw=1)
    c.drawString(MARGIN + 30, y - 66, "Daniel's Candy Bar")
    _poly(c, [(MARGIN + 30, y - 100), (MARGIN + 50, y - 80), (MARGIN + 90, y - 74), (MARGIN + 90, y - 136),
              (MARGIN + 50, y - 128), (MARGIN + 30, y - 110)], None)
    _poly(c, [(MARGIN + 90, y - 74), (MARGIN + 140, y - 84), (MARGIN + 140, y - 124), (MARGIN + 90, y - 136)], SHADE, lw=1)
    frames(c, MARGIN + 250, y - 40, ["I  agree / disagree.", "Longer is not always  ___ ."] if S() else
           ["I ___ with Manny because", "___"], bw=90)
    bottom(c, 13, 87)


def p89_mod(c):
    y = top(c, "Lesson 13 Exit Ticket")
    y = q(c, y, "1.", ["Fill in the blank with a fraction to make the statement true. Draw a matching model."])
    bw = (W - 2 * MARGIN) / 4
    for k in range(4):
        c.rect(MARGIN + k * bw, y - 110, bw, 110)
    c.rect(MARGIN, y - 150, 2 * bw, 40)
    c.rect(MARGIN + 2 * bw, y - 150, 2 * bw, 40)
    rgrid(c, MARGIN + 40, y - 12, 1, 7, 12, cw=50, shaded=(0,))
    rgrid(c, MARGIN + 2 * bw + 30, y - 18, 2, 2, 36, shaded=(1,))
    eq(c, MARGIN + 30, y - 134, [("1", "7"), "  is less than  ", ("", "")], size=13)
    eq(c, MARGIN + 2 * bw + 20, y - 134, [("1", "4"), "  is greater than  ", ("", "")], size=13)
    y -= 180
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Tatiana ate ", ("1", "2"), " of a small carrot. Louis ate ", ("1", "4"), " of a large carrot."], size=13)
    eq(c, MARGIN + 26, y - 30, ["Tatiana says, \"I ate more because ", ("1", "2"), " > ", ("1", "4"), ".\"  Do you agree? Why?"], size=13)
    draw_box(c, MARGIN + 26, y - 56, 300, 100)
    fr(c, MARGIN + 26, y - 186, "I ___ with Tatiana because ___", bw=90)
    bottom(c, 13, 89)


def p89_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Finish the sentence. Use the same whole."])
        rgrid(c, MARGIN + 60, y - 4, 1, 7, 11, cw=46, shaded=(0,))
        rgrid(c, MARGIN + 160, y - 4, 1, 4, 19, cw=46, shaded=(0,))
        eq(c, MARGIN + 240, y - 40, [("1", "7"), "  is less than  ", ("1", "")], size=15)
        return y - 100
    exit_simplified(c, 13, 89, lesson)


# ================================================================== LESSON 14

def p91(c):
    y = top(c, "Lesson 14 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Jennifer hid *half* of her birthday money in the dresser drawer. The other half",
                     "she put in her jewelry box. She hid *$8* in the drawer.",
                     "How much money did she get for her birthday?"])
    strip(c, MARGIN + 60, y - 10, 300, 50, 2)
    c.setFont("Sans-Bold", 14)
    c.drawCentredString(MARGIN + 135, y - 40, "$8")
    c.drawCentredString(MARGIN + 285, y - 40, "$8" if S() else "?")
    c.setFont("Sans", 11)
    c.drawCentredString(MARGIN + 135, y - 76, "drawer")
    c.drawCentredString(MARGIN + 285, y - 76, "jewelry box")
    y -= 120
    fr(c, MARGIN + 30, y, "$8 + $8 = $___" if S() else "$___ + $___ = $___", bw=50)
    bottom(c, 14, 91)


def p93(c):
    y = top(c, "Lesson 14 Problem Set")
    y = q(c, y, "", ["For each one:  • Copy the unit fraction to make at least *2* different wholes.",
                     "• Label the unit fractions.  • Label the whole as 1.  • Draw at least one number bond."])
    c.setFont("Sans", 11)
    c.drawString(MARGIN, y - 4, "Sample:")
    for k, n in enumerate((3, 2, 4)):
        strip(c, MARGIN + 60, y - 12 - k * 34, 40 * n, 22, n, shaded=tuple(range(n)), labels="unit")
    bond(c, MARGIN + 380, y - 14, "1", ["1/3", "1/3", "1/3"], r=15, spread=40)
    y -= 130
    for k, name in enumerate(("1. Yellow strip", "2. Brown strip")):
        rich_line(c, MARGIN, y, [(name, True)], 13.5)
        if S():
            rich_line(c, MARGIN + 180, y, [("unit fraction:  1/___   whole:  ___ copies", False)], 12)
        draw_box(c, MARGIN + 20, y - 10, W - 2 * MARGIN - 20, 180)
        y -= 220
    bottom(c, 14, 93)


def p94(c):
    y = top(c, "Lesson 14 Problem Set")
    for name in ("3. Orange square", "4. Yarn", "5. Water", "6. Clay"):
        rich_line(c, MARGIN, y, [(name, True)], 13.5)
        draw_box(c, MARGIN + 20, y - 10, W - 2 * MARGIN - 20, 116)
        y -= 146
    bottom(c, 14, 94)


def trap(c, x, y, w, h, lab):
    _poly(c, [(x, y - h), (x + w, y - h), (x + w * 0.8, y), (x + w * 0.2, y)], None)
    a, b = lab.split("/")
    sfrac(c, x + w / 2, y - h / 2, a, b, size=13)


def tri4_big(c, x, y, s):
    _poly(c, [(x, y - 2 * s * 0.87), (x + 2 * s, y - 2 * s * 0.87), (x + s, y)], None)
    c.line(x + s / 2, y - s * 0.87, x + 1.5 * s, y - s * 0.87)
    c.line(x + s / 2, y - s * 0.87, x + s, y - 2 * s * 0.87)
    c.line(x + 1.5 * s, y - s * 0.87, x + s, y - 2 * s * 0.87)


def tri4_row(c, x, y, s):
    h = s * 0.87
    for k in range(4):
        if k % 2 == 0:
            _poly(c, [(x + k / 2 * s, y - h), (x + (k / 2 + 1) * s, y - h), (x + (k / 2 + 0.5) * s, y)], None)
        else:
            _poly(c, [(x + (k - 1) / 2 * s + 0.5 * s, y), (x + (k - 1) / 2 * s + 1.5 * s, y), (x + (k + 1) / 2 * s, y - h)], None)


def p95_mod(c):
    y = top(c, "Lesson 14 Exit Ticket")
    y = q(c, y, "", ["Each shape represents the unit fraction. Draw a picture representing a possible whole."])
    rich_line(c, MARGIN, y - 30, [("1.", True)], 13.5)
    trap(c, MARGIN + 30, y - 6, 56, 44, "1/7")
    draw_box(c, MARGIN + 110, y - 4, W - 2 * MARGIN - 110, 90)
    y -= 110
    rich_line(c, MARGIN, y - 30, [("2.", True)], 13.5)
    c.rect(MARGIN + 34, y - 50, 44, 44)
    sfrac(c, MARGIN + 56, y - 28, 1, 9, size=13)
    draw_box(c, MARGIN + 110, y - 4, W - 2 * MARGIN - 110, 90)
    y -= 120
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Aileen and Jack used the same triangle for ", ("1", "4"), " to make 1 whole."], size=13)
    y = q(c, y - 26, "", ["Do you agree with Aileen or Jack? Why?"])
    tri4_big(c, MARGIN + 40, y - 4, 40)
    tri4_row(c, MARGIN + 160, y - 34, 40)
    c.setFont("Sans", 11)
    c.drawCentredString(MARGIN + 80, y - 90, "Aileen's Drawing")
    c.drawCentredString(MARGIN + 220, y - 90, "Jack's Drawing")
    fr(c, MARGIN + 30, y - 120, "I agree with ___ because ___", bw=90)
    bottom(c, 14, 95)


def p95_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["This square is *1/9*. Draw the whole: *9* squares."])
        c.rect(MARGIN + 30, y - 44, 40, 40)
        sfrac(c, MARGIN + 50, y - 24, 1, 9, size=12)
        rect_guides(c, MARGIN + 120, y - 4, 120, 120, cols=3, rows=3)
        fr(c, MARGIN + 270, y - 60, "9 ninths = ___ whole", bw=40)
        return y - 130
    exit_simplified(c, 14, 95, lesson)


# ================================================================== LESSON 15

def p97(c):
    y = top(c, "Lesson 15 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Davis makes a picture using *9* square tiles. What fraction of the picture does",
                     "1 tile represent? Draw *3* different ways Davis could make his picture."])
    if S():
        rect_guides(c, MARGIN + 20, y - 10, 270, 30, cols=9)
        rect_guides(c, MARGIN + 320, y - 10, 90, 90, cols=3, rows=3)
        cells_ = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2), (4, 2), (4, 1), (4, 0)]
        for (i, j) in cells_:
            c.setStrokeColor(GUIDE)
            c.setDash(3, 3)
            c.rect(MARGIN + 20 + i * 30, y - 60 - j * 30 - 30, 30, 30)
            c.setDash()
            c.setStrokeColor(black)
        y -= 190
    else:
        draw_box(c, MARGIN + 20, y - 6, W - 2 * MARGIN - 20, 200)
        y -= 230
    fr(c, MARGIN + 30, y, "1 tile is  1/___  of the picture.", bw=50)
    bottom(c, 15, 97)


def para2(c, x, y, s, divide=False):
    h = s * 0.87
    _poly(c, [(x, y - h), (x + s, y - h), (x + s / 2, y)], None)
    _poly(c, [(x + s / 2, y), (x + 1.5 * s, y), (x + s, y - h)], SHADE)
    if divide:
        c.setDash(3, 3)
        c.setStrokeColor(GUIDE)
        c.line(x + s, y, x + s, y - h)
        c.setDash()
        c.setStrokeColor(black)


def diamond4(c, cx, cy, r, sub=0):
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    _poly(c, pts, None)
    c.line(cx - r / 2, cy + r / 2, cx + r / 2, cy - r / 2)
    c.line(cx + r / 2, cy + r / 2, cx - r / 2, cy - r / 2)
    _poly(c, [(cx, cy), (cx + r / 2, cy + r / 2), (cx + r, cy), (cx + r / 2, cy - r / 2)], SHADE, lw=1)
    if sub:
        c.setDash(3, 3)
        c.setStrokeColor(GUIDE)
        c.line(cx + r / 4, cy + r / 4, cx + 3 * r / 4, cy - r / 4)
        c.line(cx + r / 4, cy - r / 4, cx + 3 * r / 4, cy + r / 4)
        c.setDash()
        c.setStrokeColor(black)


def p99(c):
    y = top(c, "Lesson 15 Problem Set")
    cw = (W - 2 * MARGIN) / 2
    c.setFillColor(LIGHT)
    c.rect(MARGIN, y - 36, 2 * cw, 36, fill=1)
    c.setFillColor(black)
    c.setFont("Sans-Bold", 9.5)
    c.drawCentredString(MARGIN + cw / 2, y - 14, "a. The shape is 1 whole. Write a unit")
    c.drawCentredString(MARGIN + cw / 2, y - 27, "fraction for the shaded part.")
    c.drawCentredString(MARGIN + 1.5 * cw, y - 14, "b. The SHADED part is 1 whole. Divide it to")
    c.drawCentredString(MARGIN + 1.5 * cw, y - 27, "show the same unit fraction you wrote in (a).")
    y -= 36
    rh = 104
    for k in range(5):
        top_ = y - k * rh
        c.rect(MARGIN, top_ - rh, cw, rh)
        c.rect(MARGIN + cw, top_ - rh, cw, rh)
        c.setFont("Sans-Bold", 11)
        c.drawString(MARGIN + 4, top_ - 14, f"{k + 1}.")
        for side in (0, 1):
            x0 = MARGIN + side * cw
            sub = S() and side == 1
            if k == 0:
                para2(c, x0 + 60, top_ - 16, 74, divide=sub)
            elif k == 1:
                diamond4(c, x0 + cw / 2 - 20, top_ - rh / 2, 40, sub=sub)
            elif k == 2:
                rgrid(c, x0 + 30, top_ - 20, 1, 3, 20, cw=180, shaded=(1,))
                if sub:
                    c.setDash(3, 3)
                    for t in (1, 2):
                        c.line(x0 + 30 + t * 60, top_ - 40, x0 + 30 + t * 60, top_ - 60)
                    c.setDash()
            elif k == 3:
                rgrid(c, x0 + 20, top_ - 30, 5, 1, 40, cw=40, shaded=(2,))
                if sub:
                    c.setDash(3, 3)
                    for t in range(1, 5):
                        c.line(x0 + 100 + t * 8, top_ - 30, x0 + 100 + t * 8, top_ - 70)
                    c.setDash()
            else:
                rgrid(c, x0 + 40, top_ - 14, 3, 2, 38, cw=50, shaded=(2,))
                if sub:
                    c.setDash(3, 3)
                    for t in (1, 2):
                        c.line(x0 + 140 + t * 50 / 3, top_ - 14, x0 + 140 + t * 50 / 3, top_ - 52)
                    c.line(x0 + 140, top_ - 33, x0 + 190, top_ - 33)
                    c.setDash()
            if side == 0:
                sfrac(c, x0 + cw - 30, top_ - rh / 2, "1" if S() else "", "", size=13)
    bottom(c, 15, 99)


def p100(c):
    y = top(c, "Lesson 15 Problem Set")
    y = q(c, y, "6.", ["Use the diagram to complete the statements."])
    c.rect(MARGIN + 20, y - 110, 380, 104)
    for k, (nm, f) in enumerate((("Rope A", 1), ("Rope B", 0.5), ("Rope C", 0.25))):
        yy = y - 30 - k * 30
        c.setFont("Sans", 12)
        c.drawString(MARGIN + 30, yy - 4, nm)
        c.rect(MARGIN + 100, yy - 5, 280, 10)
        c.setFillColor(SHADE)
        c.rect(MARGIN + 100, yy - 5, 280 * f, 10, fill=1)
        c.setFillColor(black)
    y -= 136
    rows = ["a. Rope ___ is  1/2  the length of Rope B.", "b. Rope ___ is  1/2  the length of Rope A.",
            "c. Rope C is  1/4  the length of Rope ___ .",
            "d. If Rope B is 1 m, then Rope A is ___ m, and Rope C is ___ m.",
            "e. If Rope A is 1 m, then Rope B is ___ m, and Rope C is ___ m."]
    if S():
        rows[3] = "d. If Rope B is 1 m, then Rope A is ___ m (2 B's), and Rope C is  1/___  m."
        rows[4] = "e. If Rope A is 1 m, then Rope B is  1/___  m, and Rope C is  1/___  m."
    y = frames(c, MARGIN + 10, y, rows, bw=40, gap=32)
    y = rule(c, y + 4)
    rich_line(c, MARGIN, y, [("7.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Ms. Fan asked the class to name the shaded fraction. Charlie said ", ("3", "4"), "."], size=13)
    eq(c, MARGIN + 26, y - 30, ["Janice said ", ("3", "2"), ". Jenna thinks they are both right. Who do you agree with?"], size=13)
    y -= 56
    x0 = MARGIN + 60
    c.rect(x0, y - 100, 220, 100)
    c.setFillColor(SHADE)
    c.rect(x0, y - 100, 220, 75, fill=1)
    c.setFillColor(black)
    c.line(x0, y - 50, x0 + 220, y - 50)
    if S():
        c.setDash(3, 3)
        c.line(x0, y - 25, x0 + 220, y - 25)
        c.line(x0, y - 75, x0 + 220, y - 75)
        c.setDash()
        frames(c, x0 + 250, y - 10, ["Whole = big rectangle → 3/4", "Whole = bottom half → 3/2",
                                     "I agree with  ___ ."], bw=70, size=12)
    else:
        fr(c, x0 + 250, y - 40, "I agree with ___ because ___", bw=70)
    bottom(c, 15, 100)


def p101_mod(c):
    y = top(c, "Lesson 15 Exit Ticket")
    rich_line(c, MARGIN, y, [("", True)], 13.5)
    eq(c, MARGIN, y, ["Ms. Silverstein asked the class to draw a model showing ", ("2", "3"), " shaded."], size=13.5)
    y = q(c, y - 28, "", ["Karol and Deb drew the models below. Do you agree with Karol's or Deb's diagram?",
                          "Explain your answer."])
    c.rect(MARGIN + 40, y - 96, 66, 84)
    c.setFillColor(SHADE)
    c.rect(MARGIN + 40, y - 96, 66, 56, fill=1)
    c.setFillColor(black)
    for a in (135, 90, 45):
        pass
    cx, cy = MARGIN + 200, y - 90
    for k, ang in enumerate((135, 90, 45)):
        import math
        a = math.radians(ang)
        L = 60
        p1 = (cx + L * 0.5 * math.cos(a + 0.35), cy + L * 0.5 * math.sin(a + 0.35))
        p2 = (cx + L * math.cos(a), cy + L * math.sin(a))
        p3 = (cx + L * 0.5 * math.cos(a - 0.35), cy + L * 0.5 * math.sin(a - 0.35))
        _poly(c, [(cx, cy), p1, p2, p3], SHADE if k != 1 else white, lw=1.2)
    c.setFont("Sans", 11)
    c.drawCentredString(MARGIN + 73, y - 112, "Karol's Diagram")
    c.drawCentredString(cx, y - 112, "Deb's Diagram")
    fr(c, MARGIN + 30, y - 150, "I agree with ___ because ___", bw=110)
    bottom(c, 15, 101)


def p101_simp(c):
    def lesson(c, y):
        eq(c, MARGIN, y, ["Draw a model with ", ("2", "3"), " shaded."], size=15)
        rect_guides(c, MARGIN + 40, y - 26, 210, 46, cols=3)
        fr(c, MARGIN + 280, y - 52, "Shade ___ of the 3 parts.", bw=40)
        return y - 90
    exit_simplified(c, 15, 101, lesson)


# ================================================================== LESSON 16

def p103(c):
    y = top(c, "Lesson 16 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Mr. Ray has finished *1 fifth* of a scarf. Draw the whole scarf. Label what he has",
                     "finished and what he still has to make. Draw a number bond with *2* parts."])
    strip(c, MARGIN + 40, y - 6, 380, 44, 5 if S() else 1, shaded=(0,) if S() else (), labels="unit" if S() else None)
    if S():
        c.setFont("Sans", 11)
        c.drawCentredString(MARGIN + 78, y - 64, "finished")
        c.drawCentredString(MARGIN + 270, y - 64, "still to make")
    y -= 100
    if S():
        bond(c, MARGIN + 140, y, "1", ["1/5", ""], r=20, spread=70)
        fr(c, MARGIN + 260, y - 60, "Still to make:  ___/5", bw=40)
    else:
        draw_box(c, MARGIN + 30, y, 300, 120, "number bond")
    bottom(c, 16, 103)


def bond_line(c, y, name, n, given):
    rich_line(c, MARGIN + 10, y, [(name, True)], 13)
    parts_ = [f"1/{n}"] * n if given else [""] * n
    bond(c, MARGIN + 120, y - 8, "1", parts_, r=13, spread=min(30, 130 / n))
    strip(c, MARGIN + 270, y - 2, 230, 26, n if S() else 1, labels="unit" if S() else None)
    labels = {k: f"{k}/{n}" for k in range(n + 1)} if S() else {}
    if S():
        labels.update({k: None for k in range(1, n, 2)})
    gline(c, MARGIN + 270, y - 64, 230, n if S() else 1, below=labels or {0: "0", 1: "1"}, ends=not S())


def p105(c):
    y = top(c, "Lesson 16 Problem Set")
    y = q(c, y, "1.", ["Draw a number bond for each unit. Partition the strip into unit fractions. Use",
                       "the strip to label the number line. Label the fractions at 0 and 1."])
    for name, n, given in (("a. Halves", 2, True), ("b. Thirds", 3, S()), ("c. Fourths", 4, False), ("d. Sixths", 6, False)):
        bond_line(c, y - 6, name, n, given)
        y -= 136
    bottom(c, 16, 105)


def p106(c):
    y = top(c, "Lesson 16 Problem Set")
    y = q(c, y, "2.", ["Trevor lets his puppy out every *1 fourth* hour. Draw a number line from 0 hours",
                       "to 1 hour for every 1 fourth hour. Include 0 fourths and 4 fourths."])
    if S():
        gline(c, MARGIN + 60, y - 40, 400, 4, below={0: "0/4", 1: "1/4", 2: None, 3: None, 4: None}, ends=False)
        c.setFont("Sans", 11)
        c.drawCentredString(MARGIN + 60, y - 92, "0 hours")
        c.drawCentredString(MARGIN + 460, y - 92, "1 hour")
    else:
        gline(c, MARGIN + 60, y - 40, 400, 1, below={0: "0 hours", 1: "1 hour"})
    y -= 130
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["A ribbon is 1 meter long. Mrs. Lee sews a bead every ", ("1", "8"), " meter, from ", ("1", "8"),
                           " m to 1 m."], size=13)
    y = q(c, y - 26, "", ["Draw a number line from 0 to 1 meter. Label all the fractions, 0 eighths to 8 eighths."])
    if S():
        lab = {k: f"{k}/8" for k in (0, 1, 2, 8)}
        lab.update({k: None for k in range(3, 8)})
        gline(c, MARGIN + 40, y - 40, 440, 8, below=lab, ends=False, dots=range(1, 9))
    else:
        gline(c, MARGIN + 40, y - 40, 440, 1, below={0: "0 m", 1: "1 m"})
    bottom(c, 16, 106)


def p107_mod(c):
    y = top(c, "Lesson 16 Exit Ticket")
    y = q(c, y, "1.", ["Draw a number bond for the unit. Partition the strip, then draw and label the fractions",
                       "on the number line. Label the fractions at 0 and 1."])
    rich_line(c, MARGIN + 10, y - 10, [("Sixths", True)], 13)
    c.circle(MARGIN + 110, y - 6, 15)
    c.setFont("Sans-Bold", 12)
    c.drawCentredString(MARGIN + 110, y - 10, "1")
    strip(c, MARGIN + 200, y - 4, 280, 26, 1)
    gline(c, MARGIN + 200, y - 66, 280, 1)
    y -= 140
    y = rule(c, y)
    y = q(c, y, "2.", ["Ms. Metcalf shares *$1* equally among *4* students. Draw a number bond and a number line."])
    draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 110)
    y -= 140
    y = frames(c, MARGIN + 26, y, ["a. Each student gets ___ of a dollar.", "b. Each student gets ___ cents."], bw=70)
    bottom(c, 16, 107)


def p107_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Share *$1* equally among *4* students."])
        bond(c, MARGIN + 110, y - 4, "$1", ["1/4", "", "", ""], r=15, spread=36)
        gline(c, MARGIN + 260, y - 30, 220, 4, below={0: "0/4", 1: "1/4", 2: None, 3: None, 4: "4/4"}, ends=False)
        fr(c, MARGIN + 30, y - 100, "Each student gets  1/___  of a dollar = 25 cents.", bw=40)
        return y - 120
    exit_simplified(c, 16, 107, lesson)


# ================================================================== LESSON 17

def p109(c):
    y = top(c, "Lesson 17 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["It is about *30* yards from home plate to first base. The batter got tagged out about",
                     "*halfway* to first base. About how many yards from home plate was he?",
                     "Draw a number line to show the point."])
    gline(c, MARGIN + 60, y - 50, 400, 2, below={0: "0 yd", 1: "1/2" if S() else "", 2: "30 yd"}, ends=False, dots=(1,) if S() else ())
    c.setFont("Sans", 11)
    c.drawCentredString(MARGIN + 60, y - 92, "home plate")
    c.drawCentredString(MARGIN + 460, y - 92, "first base")
    y -= 130
    fr(c, MARGIN + 30, y, "30 ÷ 2 = ___ yards" if S() else "He was about ___ yards from home plate.", bw=50)
    bottom(c, 17, 109)


def est_line(c, y, lab, frac, given_ends, hint_n=None):
    a, b = frac.split("/")
    rich_line(c, MARGIN, y - 4, [(lab, True)], 13)
    sfrac(c, MARGIN + 34, y - 2, a, b, size=12)
    x0, w = MARGIN + 80, 380
    n = hint_n or 1
    gline(c, x0, y - 6, w, n, ends=True)
    for x, v in ((x0, given_ends[0]), (x0 + w, given_ends[1])):
        if v:
            aa, bb = v.split("/")
            sfrac(c, x, y + 22, aa, bb, size=11)
        else:
            sfrac(c, x, y + 22, "", "", size=11)


def p111(c):
    y = top(c, "Lesson 17 Problem Set")
    y = q(c, y, "1.", ["Estimate to label the given fraction on the number line. Label the fractions at 0 and 1",
                       "above the line. Highlight the line from 0 to the point."])
    y -= 30
    for lab, fr_, n in (("a.", "1/2", 2), ("b.", "3/4", 4), ("c.", "1/4", 4), ("d.", "3/8", 8), ("e.", "7/8", 8)):
        ends = (f"0/{n}", f"{n}/{n}") if (S() or lab == "a.") else ("", "")
        est_line(c, y, lab, fr_, ends, hint_n=n if S() else None)
        y -= 98
    bottom(c, 17, 111)


def p112(c):
    y = top(c, "Lesson 17 Problem Set")
    y = q(c, y, "2.", ["Draw a number line. Mark it with eighths. Label 0 and 1 with eighths."])
    if S():
        gline(c, MARGIN + 60, y - 40, 400, 8, below={0: "0/8", 8: "8/8"}, ends=False)
    else:
        draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 70)
    y -= 90
    eq(c, MARGIN + 26, y, ["Label a point at ", ("6", "8"), " and highlight the line from 0 to the point."], size=13)
    y -= 34
    y = rule(c, y)
    y = q(c, y, "3.", ["James stretched out a rope with *5* equally spaced knots."])
    gline(c, MARGIN + 80, y - 20, 360, 4, below={k: (f"{k}/4" if S() and k in (0, 1, 4) else None if S() else "")
                                                 for k in range(5)}, ends=False, dots=range(5))
    y -= 76
    y = q(c, y, "a.", ["From the first knot to the last knot, how many equal parts? Label each fraction."])
    fr(c, MARGIN + 30, y - 4, "___ equal parts", bw=40)
    y -= 40
    y = q(c, y, "b.", ["From the beginning of the rope to the *third* knot is what fraction?"])
    fr(c, MARGIN + 30, y - 4, "___/4" if S() else "___", bw=40)
    y -= 40
    y = q(c, y, "c.", ["If the rope had *9* equally spaced knots, what fraction is measured by the first 2 knots?"])
    if S():
        gline(c, MARGIN + 80, y - 20, 360, 8, below={0: "0/8", 8: "8/8"}, ends=False, dots=range(9))
        y -= 70
    fr(c, MARGIN + 30, y - 4, "9 knots → ___ parts.  First 2 knots:  1/___" if S() else "___", bw=40)
    bottom(c, 17, 112)


def p113_mod(c):
    y = top(c, "Lesson 17 Exit Ticket")
    y = q(c, y, "1.", ["Estimate to label the given fraction on the number line. Label the fractions at 0 and 1",
                       "above the line. Highlight the line from 0 to the point."])
    y -= 34
    est_line(c, y, "", "2/4", ("", ""))
    y -= 100
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Partition the number line into eighths. Label a point at ", ("3", "8"), " and highlight it."], size=13)
    gline(c, MARGIN + 60, y - 70, 400, 1)
    bottom(c, 17, 113)


def p113_simp(c):
    def lesson(c, y):
        eq(c, MARGIN, y, ["Label ", ("3", "8"), ". Count 3 jumps. Highlight from 0."], size=15)
        gline(c, MARGIN + 60, y - 50, 400, 8, below={0: "0/8", 8: "8/8"}, ends=False)
        return y - 100
    exit_simplified(c, 17, 113, lesson)


# ================================================================== LESSON 18

def p115(c):
    y = top(c, "Lesson 18 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Hannah bought *1* yard of ribbon to wrap *4* small presents. She cuts it into equal",
                     "parts. Draw the ribbon. Show where she cuts it. Label each fourth of a yard."])
    strip(c, MARGIN + 60, y - 10, 400, 30, 4 if S() else 1, guides=S())
    lab = {0: "0", 4: "1 yd"} if not S() else {0: "0/4", 1: "1/4", 2: None, 3: None, 4: None}
    gline(c, MARGIN + 60, y - 70, 400, 4 if S() else 1, below=lab if S() else {0: "0", 1: "1 yd"}, ends=False)
    bottom(c, 18, 115)


def p117(c):
    y = top(c, "Lesson 18 Problem Set")
    y = q(c, y, "1.", ["Find the fraction at point A on the number line."])
    rich_line(c, MARGIN + 10, y - 20, [("a.", True)], 13)
    gline(c, MARGIN + 70, y - 40, 380, 3, above={2: "A"}, dots=(2,), below={1: "1/3"} if S() else None)
    fr(c, MARGIN + 30, y - 84, "A =  ___/3" if S() else "A = ___", bw=40)
    y -= 110
    rich_line(c, MARGIN + 10, y - 20, [("b.", True)], 13)
    gline(c, MARGIN + 70, y - 40, 380, 6, above={5: "A"}, dots=(5,), below={1: "1/6", 2: "2/6", 3: "3/6", 4: "4/6"})
    fr(c, MARGIN + 30, y - 94, "A =  ___/6" if S() else "A = ___", bw=40)
    y -= 110
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Which letter represents ", ("4", "4"), " on the number line?   ___"], size=13)
    gline(c, MARGIN + 70, y - 50, 380, 4, above=dict(enumerate("ABCDE")), dots=range(5),
          below={1: "1/4", 2: "2/4", 3: "3/4"} if S() else None)
    y -= 110
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Which letter represents ", ("5", "8"), " on the number line?   ___"], size=13)
    gline(c, MARGIN + 70, y - 50, 380, 8, above=dict(enumerate("ABCDEFGHI")), dots=range(9),
          below={k: f"{k}/8" for k in range(1, 5)} if S() else None)
    bottom(c, 18, 117)


def p118(c):
    y = top(c, "Lesson 18 Problem Set")
    y = q(c, y, "4.", ["Find the fractions at points A, B, and C. Fill in the boxes."])
    gline(c, MARGIN + 70, y - 40, 380, 4, above={1: "A", 2: "B", 3: "C"}, dots=(1, 2, 3),
          below={1: "1/4" if S() else None, 2: None, 3: None})
    y -= 110
    y = rule(c, y)
    y = q(c, y, "5.", ["Fill in the boxes for points A and B."])
    gline(c, MARGIN + 70, y - 40, 380, 2, above={1: "A", 2: "B"}, dots=(1, 2), below={1: None, 2: "1"})
    sfrac(c, MARGIN + 450, y - 90, "", "2" if S() else "", size=12)
    y -= 120
    y = rule(c, y)
    y = q(c, y, "6.", ["Fill in the boxes for points A and B."])
    gline(c, MARGIN + 50, y - 40, 300, 4, above={2: "A", 3: "B"}, dots=(2, 3), below={1: "1/4", 2: None, 3: None, 4: "1"})
    for k, lab in ((5, "5/4"), (6, "6/4")):
        px = MARGIN + 50 + k * 75
        c.line(px, y - 47, px, y - 33)
        a, b = lab.split("/")
        sfrac(c, px, y - 62, a, b, size=12)
    c.setLineWidth(1.6)
    c.line(MARGIN + 350, y - 40, MARGIN + 50 + 6 * 75 + 14, y - 40)
    c.setLineWidth(1)
    if S():
        rich_line(c, MARGIN + 30, y - 110, [("Count fourths:  1/4,  2/4,  3/4,  4/4 = 1,  5/4,  6/4", False)], 12)
    bottom(c, 18, 118)


def p119_mod(c):
    y = top(c, "Lesson 18 Exit Ticket")
    gline(c, MARGIN + 70, y - 40, 380, 8, above=dict(enumerate("ABCDEFGHI")), dots=range(9))
    y -= 90
    fr(c, MARGIN + 10, y, "1. What fraction could name point I?  ___", bw=70)
    y -= 70
    fr(c, MARGIN + 10, y, "2. What fraction is at point G?  ___", bw=70)
    bottom(c, 18, 119)


def p119_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Count the jumps from A to G. What fraction is point G?"])
        gline(c, MARGIN + 70, y - 30, 380, 8, above=dict(enumerate("ABCDEFGHI")), dots=range(9),
              below={1: "1/8", 2: "2/8", 3: "3/8"})
        fr(c, MARGIN + 30, y - 80, "G =  ___/8", bw=40)
        return y - 100
    exit_simplified(c, 18, 119, lesson)


# ================================================================== LESSON 19

def bug(c, x, y):
    c.setFillColor(SHADE)
    c.ellipse(x, y - 14, x + 66, y + 14, stroke=1, fill=1)
    c.setFillColor(black)
    for k in range(3):
        c.line(x + 16 + k * 16, y + 14, x + 12 + k * 16, y + 22)
        c.line(x + 16 + k * 16, y - 14, x + 12 + k * 16, y - 22)


def p123(c):
    y = top(c, "Lesson 19 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Santiago is measuring a bug. The ruler is marked in *eighths* of an inch, but some",
                     "numbers are missing. What missing number is the length of the bug?"])
    x0, w = MARGIN + 80, 400
    bug(c, x0, y - 40)
    c.setDash(3, 3)
    c.line(x0, y - 10, x0, y - 90)
    c.line(x0 + 3 * w / 8, y - 10, x0 + 3 * w / 8, y - 90)
    c.setDash()
    c.scale(1, 1)
    lab = {2: "2/8", 4: "4/8", 6: "6/8"}
    if S():
        lab.update({1: "1/8", 3: None})
    gline(c, x0, y - 90, w, 8, below=lab)
    c.setFont("Sans", 11)
    c.drawCentredString(x0 + w / 2, y - 140, "inches")
    fr(c, MARGIN + 30, y - 170, "The bug is  ___/8  inch long." if S() else "The bug is ___ inch long.", bw=40)
    bottom(c, 19, 123)


def cup(c, x, y, w, h, n, level, mark):
    c.roundRect(x, y - h, w, h, 12)
    c.setFillColor(SHADE)
    c.rect(x + 2, y - h + 2, w - 4, (h - 4) * level, stroke=0, fill=1)
    c.setFillColor(black)
    for k in range(n + 1):
        py = y - h + 6 + k * (h - 12) / n
        c.line(x + w / 2 - 6, py, x + w / 2 + 6, py)
        c.setFont("Sans", 9)
        if k == 0:
            c.drawString(x + w / 2 + 8, py - 3, "0")
        elif k == n:
            c.drawString(x + w / 2 + 8, py - 3, "1")
        elif k == mark:
            c.drawString(x + w / 2 + 8, py - 3, "A")


def p125(c):
    y = top(c, "Lesson 19 Problem Set")
    cw = (W - 2 * MARGIN) / 3
    for k in range(3):
        c.rect(MARGIN + k * cw, y - 330, cw, 330)
        c.setFont("Sans-Bold", 11)
        c.drawString(MARGIN + k * cw + 4, y - 14, f"{k + 1}.")
    vline(c, MARGIN + 40, y - 30, 160, 4, right={0: "A", 1: "B", 2: "C", 3: "D", 4: "E"}, dots=range(5),
          left={1: "1/4", 2: "2/4"} if S() else None)
    c.setFont("Sans", 10)
    for i, ln in enumerate(["A spider crawls up a wall from", "the floor (A). E is 1 foot up.",
                            "It crawls to D. How far did", "it crawl?"]):
        c.drawString(MARGIN + 6, y - 220 - i * 13, ln)
    fill(c, MARGIN + 10, y - 290, "___ feet" if not S() else "___/4 feet", size=12, bw=40)
    x2 = MARGIN + cw
    c.setFont("Sans", 10)
    cup(c, x2 + 40, y - 20, 70, 130, 8, 3 / 8, 6)
    for i, ln in enumerate(["a. A 1-cup container holds", "bubble solution. What is the", "liquid volume?"]):
        c.setFont("Sans", 10)
        c.drawString(x2 + 6, y - 172 - i * 13, ln)
    fill(c, x2 + 10, y - 220, "___ cup" if not S() else "___/8 cup", size=12, bw=40)
    c.setFont("Sans", 10)
    for i, ln in enumerate(["b. A friend's cup is filled to", "line A. What is the volume?"]):
        c.drawString(x2 + 6, y - 250 - i * 13, ln)
    fill(c, x2 + 10, y - 290, "___ cup" if not S() else "___/8 cup", size=12, bw=40)
    x3 = MARGIN + 2 * cw
    vline(c, x3 + 40, y - 30, 160, 3, right={0: "0", 1: "A", 2: "2/3", 3: "1 yard"}, dots=(1,),
          left={1: "1/3"} if False else None)
    c.setFont("Sans", 10)
    for i, ln in enumerate(["A grasshopper jumped as high", "as mark A. How high did", "it jump?"]):
        c.drawString(x3 + 6, y - 220 - i * 13, ln)
    fill(c, x3 + 10, y - 290, "___ yard" if not S() else "1/___ yard", size=12, bw=40)
    y -= 350
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["The car drove ", ("5", "6"), " of the way before it stopped for gas. Which letter?  ___"], size=13)
    gline(c, MARGIN + 70, y - 60, 380, 6, above=dict(enumerate("ABCDEFG")), dots=range(7),
          below={1: "1/6", 2: "2/6"} if S() else None)
    bottom(c, 19, 125)


def p126(c):
    y = top(c, "Lesson 19 Problem Set")
    y = q(c, y, "5.", ["Find the number at each lettered point."])
    cw = (W - 2 * MARGIN) / 4
    specs = [(6, {1: "1/6", 2: "A", 4: "B", 6: "1", 0: "0"}, (2, 4)),
             (2, {1: "A", 2: "1", 0: "0"}, (1,)),
             (8, {2: "A", 5: "B", 7: "C", 8: "1", 0: "0"}, (2, 5, 7)),
             (3, {1: "A", 2: "2/3", 3: "B", 0: "0"}, (1, 3))]
    for k, (n, lab, dots) in enumerate(specs):
        x = MARGIN + k * cw + 40
        rich_line(c, MARGIN + k * cw, y - 4, [("abcd"[k] + ".", True)], 13)
        vline(c, x, y - 20, 200, n, right=lab, dots=dots)
        letters = [v for v in lab.values() if v in "ABC" and len(v) == 1]
        for i, L in enumerate(sorted(letters)):
            fill(c, MARGIN + k * cw, y - 270 - i * 30, f"{L} = ___" if not S() else f"{L} = ___/{n}", size=12, bw=44)
    y -= 370
    y = rule(c, y)
    y = q(c, y, "6.", ["Fill in the boxes with the fractions."])
    gline(c, MARGIN + 70, y - 30, 380, 4, below={1: "1/4" if S() else None, 2: None, 3: None})
    bottom(c, 19, 126)


def p127_mod(c):
    y = top(c, "Lesson 19 Exit Ticket")
    y = q(c, y, "1.", ["Fill in the boxes to show fractions equal to one-half."])
    gline(c, MARGIN + 80, y - 30, 360, 2, below={1: None})
    gline(c, MARGIN + 80, y - 100, 360, 4, below={1: "1/4", 2: None, 3: "3/4"})
    gline(c, MARGIN + 80, y - 170, 360, 8, below={1: "1/8", 2: "2/8", 3: "3/8", 4: None, 5: "5/8", 6: "6/8", 7: "7/8"})
    y -= 230
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Which letter represents ", ("1", "4"), "?  ___"], size=13)
    vline(c, MARGIN + 340, y - 30, 180, 4, right=dict(enumerate("ABCDE")), left={0: "0", 4: "1"}, dots=range(5))
    bottom(c, 19, 127)


def p127_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Fill in the boxes. Each one is the *middle*, one-half."])
        gline(c, MARGIN + 80, y - 26, 360, 2, below={1: "1/2"})
        gline(c, MARGIN + 80, y - 90, 360, 4, below={1: "1/4", 2: None, 3: "3/4"})
        return y - 140
    exit_simplified(c, 19, 127, lesson)


def p129(c):
    y = top(c, "Lesson 19 Template")
    y = q(c, y, "", ["Fill in the boxes with fractions."])
    y -= 10
    specs = [(2, {1: None}), (4, {1: None, 2: None, 3: None}),
             (8, {1: "1/8", 2: "2/8", 3: "3/8", 4: None, 5: None, 6: None, 7: None}), (3, {1: None, 2: None}),
             (6, {1: "1/6", 2: None, 3: "3/6", 4: None, 5: "5/6"})]
    for n, lab in specs:
        if S():
            lab = dict(lab)
            first = min(lab)
            lab[first] = f"{first}/{n}"
        gline(c, MARGIN + 70, y - 20, 380, n, below=lab)
        y -= 100
    bottom(c, 19, 129)


# ================================================================== LESSON 20

def p131(c):
    y = top(c, "Lesson 20 Application Problem")
    y = rwd(c, y)
    eq(c, MARGIN, y, ["Jackson measures a cricket and a ladybug. The cricket is ", ("4", "4"), " inches long."], size=13.5)
    eq(c, MARGIN, y - 30, ["The ladybug is ", ("1", "4"), " inch long. Which bug is longer? Draw a number line to prove it."],
       size=13.5)
    y -= 60
    gline(c, MARGIN + 70, y - 40, 380, 4 if S() else 1, below={0: "0", 1: "1/4", 4: "4/4"} if S() else {0: "0", 1: "1"},
          ends=not S(), dots=(1, 4) if S() else ())
    y -= 110
    fr(c, MARGIN + 30, y, "The ___ is longer.  4/4 = ___ whole." if S() else "The ___ is longer because ___", bw=70)
    bottom(c, 20, 131)


CMP20 = [("1.", (1, 4), (3, 4), 4, "<"), ("2.", (2, 6), (3, 6), 6, None), ("3.", (1, 2), (1, 4), 4, None),
         ("4.", (2, 3), (2, 6), 6, None)]


def p133(c):
    y = top(c, "Lesson 20 Problem Set")
    y = q(c, y, "", ["Place the two fractions on the number line. Circle the fraction closest to 0.",
                     "Then compare using >, <, or =. The first problem is done for you."])
    for lab, a, b, n, given in CMP20:
        rich_line(c, MARGIN, y - 4, [(lab, True)], 13)
        cmp(c, MARGIN + 26, y - 30, a, b, given=given)
        if lab == "1.":
            gline(c, MARGIN + 220, y - 40, 260, 4, below={k: f"{k}/4" for k in range(5)}, ends=False, dots=(1, 3))
            c.circle(MARGIN + 220 + 65, y - 58, 13)
        else:
            if S():
                gline(c, MARGIN + 220, y - 40, 260, n, below={0: f"0/{n}", n: f"{n}/{n}"}, ends=False)
            else:
                gline(c, MARGIN + 220, y - 40, 260, 1)
        y -= 140
    bottom(c, 20, 133)


def story_line(c, y, n_parts, hint):
    if S():
        gline(c, MARGIN + 70, y - 30, 380, n_parts, below={0: "0", n_parts: "1"})
        rich_line(c, MARGIN + 30, y - 76, [(hint, False)], 12)
    else:
        draw_box(c, MARGIN + 26, y + 6, W - 2 * MARGIN - 26, 100)


def p134(c):
    y = top(c, "Lesson 20 Problem Set")
    rich_line(c, MARGIN, y, [("5.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["JoAnn walks ", ("5", "6"), " mile and Lupe walks ", ("7", "8"), " mile from school. Who walks the least?"],
       size=13)
    y -= 36
    if S():
        gline(c, MARGIN + 70, y - 20, 380, 6, below={5: "5/6"}, dots=(5,))
        gline(c, MARGIN + 70, y - 70, 380, 8, below={7: "7/8"}, dots=(7,))
        fr(c, MARGIN + 30, y - 120, "___ walks the least. Her point is closer to 0.", bw=80)
    else:
        draw_box(c, MARGIN + 26, y, W - 2 * MARGIN - 26, 100)
        fr(c, MARGIN + 30, y - 120, "___ walks the least because ___", bw=80)
    y -= 160
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("6.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Blue thread is ", ("2", "4"), " m. Red thread is ", ("4", "5"), " m. Which thread is shorter?"], size=13)
    y -= 36
    if S():
        gline(c, MARGIN + 70, y - 20, 380, 4, below={2: "2/4"}, dots=(2,))
        gline(c, MARGIN + 70, y - 70, 380, 5, below={4: "4/5"}, dots=(4,))
        fr(c, MARGIN + 30, y - 120, "The ___ thread is shorter.", bw=80)
    else:
        draw_box(c, MARGIN + 26, y, W - 2 * MARGIN - 26, 100)
        fr(c, MARGIN + 30, y - 120, "The ___ thread is shorter because ___", bw=80)
    y -= 160
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("7.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Noodles: ", ("7", "8"), " ft, ", ("3", "4"), " ft, and ", ("2", "2"), " ft. Compare with <, >, or =."],
       size=13)
    y -= 36
    if S():
        gline(c, MARGIN + 70, y - 20, 380, 8, below={6: "6/8", 7: "7/8", 8: "2/2"}, dots=(6, 7, 8), ends=False)
        eq(c, MARGIN + 30, y - 76, ["(3/4 = 6/8)   ", ("3", "4"), "  <  ", ("", ""), "  <  ", ("", "")], size=15)
    else:
        draw_box(c, MARGIN + 26, y, W - 2 * MARGIN - 26, 80)
        fr(c, MARGIN + 30, y - 100, "Number sentence: ___", bw=200)
    bottom(c, 20, 134)


def p135_mod(c):
    y = top(c, "Lesson 20 Exit Ticket")
    y = q(c, y, "", ["Place the two fractions on the number line. Circle the fraction closest to 0.",
                     "Then compare using >, <, or =."])
    for lab, a, b in (("1.", (3, 5), (1, 5)), ("2.", (1, 2), (3, 4))):
        rich_line(c, MARGIN, y - 4, [(lab, True)], 13)
        cmp(c, MARGIN + 26, y - 30, a, b)
        gline(c, MARGIN + 220, y - 40, 260, 1)
        y -= 120
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Ken lives ", ("2", "3"), " mile from the park. Dan lives ", ("2", "6"), " mile from the park."], size=13)
    y = q(c, y - 28, "", ["Draw a number line. Who lives closer to the park? Explain."])
    draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 100)
    fr(c, MARGIN + 30, y - 130, "___ lives closer because ___", bw=90)
    bottom(c, 20, 135)


def p135_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Place both fractions. The one closer to 0 is smaller."])
        cmp(c, MARGIN + 26, y - 30, (3, 5), (1, 5))
        gline(c, MARGIN + 220, y - 40, 260, 5, below={0: "0/5", 5: "5/5"}, ends=False)
        return y - 100
    exit_simplified(c, 20, 135, lesson)


# ================================================================== build

PAGES = [p71, p73, p74, (p75_mod, p75_simp), p77, p79, p80, (p81_mod, p81_simp), p83, p85, p86, p87,
         (p89_mod, p89_simp), p91, p93, p94, (p95_mod, p95_simp), p97, p99, p100, (p101_mod, p101_simp),
         p103, p105, p106, (p107_mod, p107_simp), p109, p111, p112, (p113_mod, p113_simp), p115, p117, p118,
         (p119_mod, p119_simp), p123, p125, p126, (p127_mod, p127_simp), p129, p131, p133, p134,
         (p135_mod, p135_simp)]


def build(simp, out):
    M.simp = simp
    c = canvas.Canvas(out, pagesize=letter)
    c.setTitle(f"Grade 3 Module 5 Lessons 11-20 – {'Simplified' if simp else 'Modified'}")
    for p in PAGES:
        f = (p[1] if simp else p[0]) if isinstance(p, tuple) else p
        f(c)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    build(False, "G3_M5_L11-20_Modified.pdf")
    build(True, "G3_M5_L11-20_Simplified.pdf")
