"""Grade 3 Module 5, Lessons 21-30 (+ Lesson 31 Application Problem): MODIFIED and SIMPLIFIED.

Same rules as module5_lessons1_10.py / module5_lessons11_20.py.
Run: python3 module5_lessons21_30.py -> G3_M5_L21-31_Modified.pdf, G3_M5_L21-31_Simplified.pdf
"""
from reportlab.lib.colors import black, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

import module5_lessons1_10 as m5
import module5_lessons11_20 as m11
from build_module2 import MARGIN, W, rich_line
from fraction_kit import GUIDE, LIGHT, SHADE, bond, circle, rgrid, sfrac, strip
from modified_test_kit import SOFT
from module4_lessons1_8 import M, fr, frames, q, rule, rwd

S = m5.S
top = m5.top
bottom = m5.bottom
draw_box = m5.draw_box
rect_guides = m5.rect_guides
exit_simplified = m5.exit_simplified
eq = m11.eq
gline = m11.gline
cmp = m11.cmp

m5.OBJ.update({
    21: "Understand distance and position on the number line as strategies for comparing fractions.",
    22: "Show that equivalent fractions have the same size, though not necessarily the same shape.",
    23: "Recognize and show that equivalent fractions refer to the same point on the number line.",
    24: "Generate simple equivalent fractions by using visual fraction models and the number line.",
    25: "Express whole numbers as fractions and recognize equivalence with different units.",
    26: "Express whole number fractions on the number line when the unit interval is 1.",
    27: "Decompose whole number fractions greater than 1 using whole number equivalence with models.",
    28: "Explain equivalence by manipulating units and reasoning about their size.",
    29: "Compare fractions with the same numerator pictorially.",
    30: "Compare fractions with the same denominator pictorially.",
    31: "Compare same-numerator fractions using <, >, or =, and use a model to reason about size.",
})
m5.LC.update({
    21: ([247, 385], [613, 248], (2, 5), (3, 4), (10, 2), (12, 3)),
    22: ([368, 457], [524, 286], (3, 6), (4, 5), (18, 3), (20, 5)),
    23: ([179, 254], [731, 465], (2, 8), (5, 3), (16, 2), (15, 5)),
    24: ([586, 239], [842, 357], (4, 4), (3, 9), (12, 4), (27, 3)),
    25: ([293, 468], [620, 374], (5, 2), (6, 4), (25, 5), (24, 4)),
    26: ([345, 376], [913, 547], (3, 7), (2, 8), (21, 3), (16, 2)),
    27: ([457, 268], [705, 438], (4, 5), (6, 3), (20, 4), (18, 3)),
    28: ([386, 175], [852, 469], (2, 9), (5, 5), (18, 2), (30, 5)),
    29: ([519, 293], [634, 288], (4, 7), (3, 6), (28, 4), (24, 3)),
    30: ([676, 258], [921, 654], (5, 4), (6, 6), (35, 5), (36, 6)),
})

RIGHT = W - MARGIN


# ------------------------------------------------------------------ helpers

def lab(c, x, y, v, size=11):
    """Label centred at x: 'a/b' stacked fraction (bar at y), None blank fraction box, '' nothing, else text."""
    if v is None:
        sfrac(c, x, y, "", "", size=size)
    elif v == "":
        return
    elif "/" in v:
        a, b = v.split("/")
        sfrac(c, x, y, a, b, size=size)
    else:
        c.setFont("Sans-Bold", size + 1)
        c.drawCentredString(x, y - 4, v)


def fline(c, x, y, w, n, above=None, below=None, dots=(), ticks=True, size=11, short=()):
    """Number line from x to x+w split in n parts. above/below: {i: label} (see lab)."""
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
        if ticks or i in (0, n):
            t = 4 if i in short else 7
            c.line(px, y - t, px, y + t)
        if i in dots:
            c.circle(px, y, 4, fill=1)
        if i in above:
            lab(c, px, y + 24, above[i], size)
        if i in below:
            lab(c, px, y - 20, below[i], size)


def blank_line(c, x, y, w, left="0", right="1"):
    fline(c, x, y, w, 1, below={0: left, 1: right})


def flower(c, x, y, r=7):
    c.setFillColor(LIGHT)
    for k in range(5):
        import math
        a = math.radians(90 + k * 72)
        c.circle(x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a), r * 0.6, stroke=1, fill=1)
    c.setFillColor(SHADE)
    c.circle(x, y, r * 0.45, stroke=1, fill=1)
    c.setFillColor(black)


def tiles(c, x, y, cells, flowers, s=34):
    """cells: (col, row) squares; flowers: set of cells with a flower."""
    for (i, j) in cells:
        c.setLineWidth(1.5)
        c.rect(x + i * s, y - (j + 1) * s, s, s)
        c.setLineWidth(1)
        if (i, j) in flowers:
            flower(c, x + i * s + s / 2, y - j * s - s / 2)


def rows_rect(c, x, y, w, h, n, shaded, guides=False):
    """Rectangle cut into n stacked rows (top-left x,y); shade the bottom `shaded` rows."""
    for k in range(n):
        if k >= n - shaded:
            c.setFillColor(SHADE)
            c.rect(x, y - (k + 1) * h / n, w, h / n, stroke=0, fill=1)
    c.setFillColor(black)
    if guides:
        c.setStrokeColor(GUIDE)
        c.setDash(2, 3)
    for k in range(1, n):
        c.line(x, y - k * h / n, x + w, y - k * h / n)
    c.setDash()
    c.setStrokeColor(black)
    c.setLineWidth(1.5)
    c.rect(x, y - h, w, h)
    c.setLineWidth(1)


def compare_rows(c, x, y, rows, w=300, h=24, gap=30, size=12, guides=False):
    """rows: [(text, n, shaded_count)] -> label + fraction strip. Returns bottom y."""
    for k, (t, n, sh) in enumerate(rows):
        yy = y - k * gap
        c.setFont("Sans", size)
        c.drawString(x, yy - h / 2 - 4, t)
        strip(c, x + 90, yy, w, h, n, shaded=tuple(range(sh)), guides=guides)
    return y - len(rows) * gap


def brace(c, x0, x1, y, depth=8):
    c.line(x0, y, x0, y - depth)
    c.line(x0, y - depth, x1, y - depth)
    c.line(x1, y, x1, y - depth)
    c.line((x0 + x1) / 2, y - depth, (x0 + x1) / 2, y - depth - 6)


def bigbox(c, x, y, text=None):
    """Dotted answer box for a fraction (book p177)."""
    c.setStrokeColor(GUIDE)
    c.setDash(2, 2)
    c.rect(x - 15, y - 44, 30, 44)
    c.setDash()
    c.setStrokeColor(black)
    if text:
        a, b = text.split("/")
        sfrac(c, x, y - 22, a, b, size=13)


def wholes(c, x, y, k, n, w=26, h=50, gap=8, shaded=None):
    """k wholes, each cut into n stacked parts. shaded = total shaded parts (default all)."""
    total = k * n if shaded is None else shaded
    for i in range(k):
        rows_rect(c, x + i * (w + gap), y, w, h, n, max(0, min(n, total - i * n)))
    return x + k * (w + gap) - gap


# ================================================================== LESSON 21

def p137(c):
    y = top(c, "Lesson 21 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Thomas has *1* sheet of paper. He wants to punch *4* equally spaced holes along",
                     "the edge. Label a number line from 0 at the start of the paper to 1 at the end.",
                     "Show where to punch the holes. What fraction is at the *fourth* hole?"])
    x0, w = MARGIN + 50, 400
    c.setLineWidth(1.5)
    c.rect(x0, y - 70, w, 60)
    c.setLineWidth(1)
    if S():
        for k in range(1, 5):
            c.circle(x0 + k * w / 5, y - 22, 5)
            c.setFont("Sans", 10)
            c.drawCentredString(x0 + k * w / 5, y - 42, f"hole {k}")
        fline(c, x0, y - 110, w, 5, below={0: "0/5", 1: "1/5", 2: None, 3: None, 4: None, 5: "5/5"},
              above={0: "0", 5: "1"}, dots=(1, 2, 3, 4))
        frames(c, MARGIN + 30, y - 170, ["4 holes make ___ equal parts.  The unit is fifths.",
                                         "The fourth hole is at  ___/5 ."], bw=44)
    else:
        c.setFont("Sans", 10)
        c.drawString(x0 + 6, y - 22, "Thomas's paper")
        blank_line(c, x0, y - 110, w)
        frames(c, MARGIN + 30, y - 170, ["4 holes make ___ equal parts.  The unit is ___.",
                                         "The fourth hole is at ___ ."], bw=60)
    bottom(c, 21, 137)


def p139(c):
    y = top(c, "Lesson 21 Problem Set")
    y = q(c, y, "1.", ["Divide each number line into the given unit. Then, place the fractions."])
    specs = (("a. halves", 2, ["1/2", "2/2", "0/2"], {1: None, 2: "2/2"}),
             ("b. fourths", 4, ["3/4", "1/4", "2/4"], {1: None, 2: "2/4", 3: None}),
             ("c. eighths", 8, ["5/8", "2/8", "4/8", "0/8"], {0: None, 2: None, 4: None, 5: "5/8"}))
    for name, n, fracs, given in specs:
        rich_line(c, MARGIN + 10, y - 4, [(name, True)], 12.5)
        xx = MARGIN + 110
        for f in fracs:
            a, b = f.split("/")
            sfrac(c, xx, y, a, b, size=11)
            xx += 26
        if S():
            fline(c, MARGIN + 60, y - 58, 400, n, above=given, below={0: "0", n: "1"})
        else:
            blank_line(c, MARGIN + 60, y - 50, 400)
        y -= 92
    y = rule(c, y + 8)
    y = q(c, y, "2.", ["Use the number lines above to compare using >, <, or =."])
    if S():
        rich_line(c, MARGIN + 26, y + 2, [("Farther from 0 → greater.", False)], 11.5)
        y -= 12
    pairs = [("1/2", "0/2"), ("4/8", "2/8"), ("1/4", "2/4"),
             ("2/8", "0/8"), ("0/2", "1/2"), ("0/8", "5/8"),
             ("3/4", "1/4"), ("4/8", "5/8"), ("3/4", "2/4")]
    for k, (a, b) in enumerate(pairs):
        xx = MARGIN + 30 + (k % 3) * 165
        yy = y - 26 - (k // 3) * 54
        cmp(c, xx, yy, tuple(a.split("/")), tuple(b.split("/")), size=15)
    bottom(c, 21, 139)


def p140(c):
    y = top(c, "Lesson 21 Problem Set")
    y = q(c, y, "3.", ["Choose a *greater than* comparison you made in Problem 2. Use pictures,",
                       "numbers, and words to explain how you made that comparison."])
    if S():
        eq(c, MARGIN + 30, y - 6, ["Example:  ", ("3", "4"), "  >  ", ("1", "4")], size=15)
        fline(c, MARGIN + 70, y - 60, 380, 4, below={0: "0/4", 1: "1/4", 3: "3/4", 4: "4/4"}, dots=(1, 3))
        frames(c, MARGIN + 30, y - 110, ["3/4 is ___ (farther / closer) from 0 than 1/4.",
                                         "So 3/4 is ___ (greater / less)."], bw=70)
        y -= 200
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 140, "Picture")
        fr(c, MARGIN + 30, y - 168, "___  >  ___   because  ___", bw=70)
        y -= 210
    y = rule(c, y)
    y = q(c, y, "4.", ["Choose a *less than* comparison you made in Problem 2. Explain it a",
                       "different way than you did in Problem 3."])
    if S():
        eq(c, MARGIN + 30, y - 6, ["Example:  ", ("4", "8"), "  <  ", ("5", "8")], size=15)
        compare_rows(c, MARGIN + 30, y - 30, [("4 eighths", 8, 4), ("5 eighths", 8, 5)], w=320)
        frames(c, MARGIN + 30, y - 110, ["4 eighths has ___ (fewer / more) shaded parts.",
                                         "So 4/8 is ___ (greater / less) than 5/8."], bw=70)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 140, "Picture")
        fr(c, MARGIN + 30, y - 168, "___  <  ___   because  ___", bw=70)
    bottom(c, 21, 140)


def p141_mod(c):
    y = top(c, "Lesson 21 Exit Ticket")
    y = q(c, y, "1.", ["Divide the number line into sixths. Then, place the fractions."])
    for k, f in enumerate(("2/6", "5/6", "0/6")):
        a, b = f.split("/")
        sfrac(c, MARGIN + 110 + k * 28, y, a, b, size=11)
    c.setFont("Sans-Bold", 12)
    c.drawString(MARGIN + 40, y - 4, "sixths")
    blank_line(c, MARGIN + 60, y - 50, 400)
    y -= 100
    y = q(c, y, "2.", ["Use the number line above to compare using >, <, or =."])
    for k, (a, b) in enumerate((("2", "6"), ("5", "6")), ):
        pass
    for k, (a, b) in enumerate(((("2", "6"), ("5", "6")), (("2", "6"), ("0", "6")), (("5", "6"), ("0", "6")))):
        cmp(c, MARGIN + 30 + k * 165, y - 22, a, b)
    y -= 70
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Which is larger:  ", ("2", "6"), "  or  ", ("5", "6"), " ?  Use words, pictures, and numbers."],
       size=13.5)
    draw_box(c, MARGIN + 26, y - 26, W - 2 * MARGIN - 26, 110)
    fr(c, MARGIN + 30, y - 166, "___ is larger because ___", bw=80)
    bottom(c, 21, 141)


def p141_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Place 2/6 and 5/6. The one farther from 0 is greater."])
        fline(c, MARGIN + 70, y - 34, 380, 6, below={0: "0/6", 2: None, 5: None, 6: "6/6"})
        cmp(c, MARGIN + 150, y - 96, ("2", "6"), ("5", "6"))
        return y - 120
    exit_simplified(c, 21, 141, lesson)


# ================================================================== LESSON 22

TILE_SHAPES = [
    ([(0, 0), (1, 0), (1, 1)], {(0, 0), (1, 1)}),
    ([(0, 0), (-1, 1), (0, 1)], {(-1, 1), (0, 1)}),
    ([(0, 0), (1, 0), (0, 1), (1, 1)], {(1, 0), (0, 1)}),
    ([(0, 0), (0, 1), (0, 2)], {(0, 0), (0, 2)}),
]


def p145(c):
    y = top(c, "Lesson 22 Problem Set")
    y = q(c, y, "1.", ["Ava uses tiles to make shapes. Label the fraction of each shape made of",
                       "flower tiles. Then circle the shapes that show *equivalent* fractions."])
    xs = (MARGIN + 20, MARGIN + 175, MARGIN + 270, MARGIN + 410)
    for k, (cells, fl) in enumerate(TILE_SHAPES):
        tiles(c, xs[k], y - 6, cells, fl)
        fx = xs[k] + (12 if k != 1 else -10)
        if S():
            fr(c, fx, y - 140, "___/" + str(len(cells)), bw=30)
        else:
            fr(c, fx, y - 140, "___", bw=50)
    if S():
        rich_line(c, MARGIN + 20, y - 166, [("Top = flower tiles.  Bottom = all tiles.", False)], 12)
    y -= 190
    y = rule(c, y)
    y = q(c, y, "2.", ["Draw to partition each pizza into *halves* in different ways.",
                       "a. Shade 1 equal part of each pizza."])
    if S():
        circle(c, MARGIN + 140, y - 60, 52, 2, guides=True, start=90)
        circle(c, MARGIN + 340, y - 60, 52, 2, guides=True, start=0)
        c.setFont("Sans", 10)
        c.drawCentredString(MARGIN + 140, y - 126, "trace the line")
        c.drawCentredString(MARGIN + 340, y - 126, "trace the line")
    else:
        circle(c, MARGIN + 140, y - 60, 52, 1)
        circle(c, MARGIN + 340, y - 60, 52, 1)
    y -= 150
    y = q(c, y, "b.", ["Do the shaded parts show equivalent fractions? Explain."])
    if S():
        fr(c, MARGIN + 30, y - 6, "Yes / No.  Each shaded part is  1/___  of the same pizza.", bw=40)
    else:
        fr(c, MARGIN + 30, y - 6, "___ , because ___", bw=110)
    bottom(c, 22, 145)


def two_wholes(c, y, kind, n, sh, cap):
    """Two same-size wholes partitioned two ways (Simplified) or blank (Modified)."""
    if kind == "cracker":
        w, h = 70, 120
        xs = (MARGIN + 130, MARGIN + 300)
        if S():
            rect_guides(c, xs[0], y, w, h, 1, n)
            rect_guides(c, xs[1], y, w, h, 2, n // 2)
        else:
            for x in xs:
                c.setLineWidth(1.5)
                c.rect(x, y - h, w, h)
                c.setLineWidth(1)
    else:
        w, h = 200, 50
        xs = (MARGIN + 20, MARGIN + 260)
        if S():
            rect_guides(c, xs[0], y, w, h, n, 1)
            rect_guides(c, xs[1], y, w, h, n // 2, 2)
        else:
            for x in xs:
                c.setLineWidth(1.5)
                c.rect(x, y - h, w, h)
                c.setLineWidth(1)
    return y - h


def p146(c):
    y = top(c, "Lesson 22 Problem Set")
    y = q(c, y, "3.", ["Draw to partition the crackers into *fourths* in different ways.",
                       "a. Shade *3* equal parts of each cracker."])
    y = two_wholes(c, y - 4, "cracker", 4, 3, "") - 18
    y = q(c, y, "b.", ["Do the shaded parts show equivalent fractions? Explain."])
    fr(c, MARGIN + 30, y - 4, ("Yes / No.  Both crackers show  ___/4 ." if S() else "___ , because ___"), bw=60)
    y -= 46
    y = rule(c, y)
    y = q(c, y, "4.", ["Draw to partition each fraction strip into *eighths*.",
                       "a. Shade *5* equal parts of each strip in different ways."])
    y = two_wholes(c, y - 4, "strip", 8, 5, "") - 18
    y = q(c, y, "b.", ["Do the shaded parts show equivalent fractions? Explain."])
    fr(c, MARGIN + 30, y - 4, ("Yes / No.  Both strips show  ___/8 ." if S() else "___ , because ___"), bw=60)
    bottom(c, 22, 146)


def p147(c):
    y = top(c, "Lesson 22 Problem Set")
    y = q(c, y, "5.", ["Ben and Jenna each get a same-size candy bar.",
                       "Ben partitions his candy bar into *6* equal parts."])
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(MARGIN + 110, y - 2, "Ben's Candy Bar")
    c.drawCentredString(MARGIN + 370, y - 2, "Jenna's Candy Bar")
    rgrid(c, MARGIN + 20, y - 10, 3, 2, 34, cw=60)
    if S():
        rect_guides(c, MARGIN + 280, y - 10, 180, 68, 6, 1)
    else:
        c.setLineWidth(1.5)
        c.rect(MARGIN + 280, y - 78, 180, 68)
        c.setLineWidth(1)
    y -= 110
    y = q(c, y, "a.", ["Draw to show how Jenna can partition her bar into 6 equal parts a different way."])
    y -= 20
    y = q(c, y, "b.", ["Ben and Jenna each eat *4* parts. Do they eat the same fractional amount?",
                       "Explain."])
    if S():
        frames(c, MARGIN + 30, y - 6, ["Ben ate  ___/6 .   Jenna ate  ___/6 .",
                                       "Yes / No.  The bars are the same ___ ."], bw=50)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 120)
        fr(c, MARGIN + 30, y - 150, "___ , because ___", bw=110)
    bottom(c, 22, 147)


def p149_mod(c):
    y = top(c, "Lesson 22 Exit Ticket")
    y = q(c, y, "1.", ["Draw to partition each fraction strip into *thirds*.",
                       "a. Shade *2* equal parts of each strip in different ways."])
    for x in (MARGIN + 20, MARGIN + 270):
        c.setLineWidth(1.5)
        c.rect(x, y - 58, 210, 50)
        c.setLineWidth(1)
    y -= 90
    y = q(c, y, "b.", ["Do the shaded parts show equivalent fractions? Explain."])
    draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 90)
    fr(c, MARGIN + 30, y - 120, "___ , because ___", bw=110)
    bottom(c, 22, 149)


def p149_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Trace the lines. Shade *2* parts of each strip."])
        rect_guides(c, MARGIN + 30, y - 4, 190, 54, 3, 1)
        rect_guides(c, MARGIN + 270, y - 4, 190, 54, 1, 3)
        fr(c, MARGIN + 30, y - 84, "Both strips show  ___/3 .   Equivalent?  Yes / No", bw=40)
        return y - 100
    exit_simplified(c, 22, 149, lesson)


# ================================================================== LESSON 23

def p153(c):
    y = top(c, "Lesson 23 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Dorothea is training to run a *2*-mile race. She marks her start and the finish line.",
                     "She places a mark at *1* mile. Then she places a mark halfway between the start",
                     "and 1 mile, and another mark halfway between 1 mile and the finish."])
    y = q(c, y - 4, "a.", ["Draw and label a number line to show the points Dorothea marks."])
    if S():
        fline(c, MARGIN + 60, y - 50, 400, 4, dots=range(5),
              below={0: "0", 1: None, 2: "1", 3: None, 4: "2"},
              above={0: "start", 2: "1 mile", 4: "finish"})
        c.setFont("Sans", 10)
        c.drawCentredString(MARGIN + 160, y - 106, "halfway")
        c.drawCentredString(MARGIN + 360, y - 106, "halfway")
    else:
        fline(c, MARGIN + 60, y - 50, 400, 2, below={0: "0", 1: "1", 2: "2"})
        c.setFont("Sans", 11)
        c.drawCentredString(MARGIN + 260, y - 96, "miles")
    y -= 130
    y = q(c, y, "b.", ["What fractional unit does Dorothea make as she marks the points on her run?"])
    if S():
        frames(c, MARGIN + 30, y - 4, ["The 2-mile run is cut into ___ equal parts.",
                                       "The unit is  ___ (halves / fourths)  of her run."], bw=60)
    else:
        fr(c, MARGIN + 30, y - 4, "The unit is ___ .", bw=100)
    bottom(c, 23, 153)


def p154(c):
    y = top(c, "Lesson 23 Application Problem")
    y = q(c, y, "c.", ["What fraction of her run has she completed when she reaches the *third* marker?"])
    if S():
        fline(c, MARGIN + 60, y - 50, 400, 4, dots=(0, 1, 2, 3),
              below={0: "0/4", 1: "1/4", 2: "2/4", 3: None, 4: "4/4"},
              above={1: "1st", 2: "2nd", 3: "3rd"})
        rich_line(c, MARGIN + 60, y - 110, [("Count the jumps from the start.", False)], 13)
        fr(c, MARGIN + 30, y - 150, "At the third marker she has run  ___/4  of her run.", bw=40)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 140, "Draw a number line.")
        fr(c, MARGIN + 30, y - 180, "She has completed ___ of her run.", bw=60)
    bottom(c, 23, 154)


def two_scale(c, x, y, w, top_n, bot_n, top_lab, bot_lab, top_vals, bot_vals):
    """Number line with one unit above (top_n parts) and another below (bot_n parts)."""
    fline(c, x, y, w, bot_n, ticks=True, below={i: v for i, v in bot_vals.items()})
    for i in range(top_n + 1):
        px = x + i * w / top_n
        c.setLineWidth(2)
        c.line(px, y, px, y + 10)
        c.setLineWidth(1)
        if i in top_vals:
            lab(c, px, y + 26, top_vals[i])
    c.setFont("Sans-Bold", 11)
    c.drawRightString(x - 22, y + 22, top_lab)
    c.drawRightString(x - 22, y - 24, bot_lab)


def p155(c):
    y = top(c, "Lesson 23 Problem Set")
    y = q(c, y, "1.", ["Use the units on the left to count up on the number line. Label the missing",
                       "fractions in the boxes."])
    x0, w = MARGIN + 110, 360
    if S():
        two_scale(c, x0, y - 50, w, 2, 4, "halves", "fourths", {0: None, 1: "1/2", 2: "2/2"},
                  {0: "0/4", 1: None, 2: "2/4", 3: "3/4", 4: None})
        two_scale(c, x0, y - 160, w, 2, 6, "halves", "sixths", {0: "0/2", 1: "1/2", 2: None},
                  {0: "0/6", 1: "1/6", 2: None, 3: "3/6", 4: None, 5: "5/6", 6: None})
    else:
        two_scale(c, x0, y - 50, w, 2, 4, "halves", "fourths", {0: None, 1: "1/2", 2: "2/2"},
                  {0: "0/4", 1: None, 2: None, 3: "3/4", 4: None})
        two_scale(c, x0, y - 160, w, 2, 6, "halves", "sixths", {0: None, 1: "1/2", 2: None},
                  {0: "0/6", 1: None, 2: None, 3: None, 4: None, 5: "5/6", 6: None})
    y -= 220
    y = rule(c, y)
    y = q(c, y, "2.", ["Use the number lines in Problem 1 to:"])
    for t in ("• Color fractions equal to *0* green.", "• Color fractions equal to *1 half* blue.",
              "• Color fractions equal to *1* yellow."):
        y = q(c, y, "", ["    " + t], size=13)
    if S():
        rich_line(c, MARGIN + 30, y, [("Fractions that are equal sit on the same point.", False)], 12)
        y -= 20
    y = rule(c, y)
    y = q(c, y, "3.", ["Use the number lines in Problem 1 to make the number sentences true."])
    eq(c, MARGIN + 40, y - 20, [("0", "2"), " = ", ("", "4")], size=20)
    eq(c, MARGIN + 190, y - 20, [("6", "6"), " = ", ("2", "")], size=20)
    eq(c, MARGIN + 330, y - 20, [("1", "2"), " = ", ("", "4"), " = ", ("", "6")], size=20)
    bottom(c, 23, 155)


def p156(c):
    y = top(c, "Lesson 23 Problem Set")
    y = q(c, y, "4.", ["Jack and Jill use same-size rain gauges. Jack's gauge is marked in fourths of an",
                       "inch. Jill's is marked in eighths of an inch."])
    eq(c, MARGIN + 26, y, ["Jack's gauge measured  ", ("2", "4"), "  inch of rain. They had the same amount."], size=13.5)
    y = q(c, y - 30, "", ["What did Jill's gauge read? Draw a number line to explain."])
    if S():
        two_scale(c, MARGIN + 120, y - 50, 340, 4, 8, "Jack: fourths", "Jill: eighths",
                  {0: "0/4", 1: "1/4", 2: "2/4", 3: "3/4", 4: "4/4"},
                  {0: "0/8", 1: "1/8", 2: "2/8", 3: "3/8", 4: None, 8: "8/8"})
        c.circle(MARGIN + 120 + 170, y - 50, 4, fill=1)
        fr(c, MARGIN + 30, y - 106, "2/4 inch  =  ___/8  inch", bw=40)
        y -= 140
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 120)
        fr(c, MARGIN + 30, y - 146, "Jill's gauge read ___ inch.", bw=60)
        y -= 180
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("5.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Baby brother Rosco says there was  ", ("1", "2"), "  inch of rain. Is he right?"], size=13.5)
    y = q(c, y - 30, "", ["Use words and a number line to explain."])
    if S():
        two_scale(c, MARGIN + 120, y - 50, 340, 2, 4, "halves", "fourths",
                  {0: "0/2", 1: "1/2", 2: "2/2"}, {0: "0/4", 1: "1/4", 2: "2/4", 3: "3/4", 4: "4/4"})
        frames(c, MARGIN + 30, y - 106, ["2/4  and  1/2  are at the ___ point.", "Rosco is right / wrong."], bw=60)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 110)
        fr(c, MARGIN + 30, y - 136, "Rosco is ___ because ___", bw=90)
    bottom(c, 23, 156)


def p157_mod(c):
    y = top(c, "Lesson 23 Exit Ticket")
    y = q(c, y, "", ["After school, Claire told her mother that 1 whole is the same as 2/2 and 6/6.",
                     "Her mother asked why, but Claire couldn't explain."])
    eq(c, MARGIN, y, ["Use a number line and words to show why  1 = ", ("2", "2"), " = ", ("6", "6"), " ."], size=13.5)
    draw_box(c, MARGIN, y - 26, W - 2 * MARGIN, 200, "Number line")
    frames(c, MARGIN + 10, y - 260, ["2/2, 6/6, and 1 are all at ___ on the number line.", "So 1 = 2/2 = 6/6 because ___"],
           bw=80)
    bottom(c, 23, 157)


def p157_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Show why  1 = 2/2 = 6/6 . Fill in the boxes."])
        two_scale(c, MARGIN + 110, y - 44, 360, 2, 6, "halves", "sixths",
                  {0: "0/2", 1: "1/2", 2: None}, {0: "0/6", 1: "1/6", 2: "2/6", 3: "3/6", 4: "4/6", 5: "5/6", 6: None})
        fr(c, MARGIN + 20, y - 100, "1 = 2/2 = 6/6.  They are at the same ___ .", bw=60)
        return y - 116
    exit_simplified(c, 23, 157, lesson)


# ================================================================== LESSON 24

def p159(c):
    y = top(c, "Lesson 24 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Mr. Ramos puts a wire on the wall. He puts *9* nails equally spaced along the wire.",
                     "Draw a number line for the wire from 0 at the start to 1 at the end.",
                     "Mark each fraction where Mr. Ramos puts a nail."])
    if S():
        fline(c, MARGIN + 60, y - 40, 400, 8, dots=range(9),
              below={0: "0/8", 1: "1/8", 2: "2/8", 3: None, 4: None, 5: None, 6: None, 7: None, 8: "8/8"})
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 60, y - 90, "9 nails (dots) make 8 equal parts: eighths.")
        y -= 110
    else:
        blank_line(c, MARGIN + 60, y - 40, 400)
        y -= 80
    y = q(c, y, "a.", ["Build a number bond with unit fractions to 1 whole."])
    if S():
        bond(c, MARGIN + 250, y - 14, "1", ["1/8", "1/8", ""] + [""] * 5, r=14, spread=34)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 100)
    y -= 120
    rich_line(c, MARGIN, y, [("b.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Write the fraction of the nail that is equal to  ", ("1", "2"), "  of the wire."], size=13.5)
    fr(c, MARGIN + 30, y - 40, ("1/2  =  ___/8" if S() else "___  =  1/2"), bw=40)
    bottom(c, 24, 159)


def p161(c):
    y = top(c, "Lesson 24 Problem Set")
    y = q(c, y, "1.", ["Write the missing parts of the fractions."])
    # pair 1: 4/4 = ?/8 squares
    x = MARGIN + 10
    rgrid(c, x, y - 4, 2, 2, 28, shaded=range(4))
    rgrid(c, x + 70, y - 4, 2, 2, 28, shaded=range(4))
    for (a, b) in (((x + 70, y - 4), (x + 126, y - 60)), ((x + 70, y - 32), (x + 98, y - 60)),
                   ((x + 98, y - 4), (x + 126, y - 32))):
        c.line(a[0], a[1], b[0], b[1])
    eq(c, x + 20, y - 100, [("4", "4"), " = ", ("" if S() else "", "8")], size=16)
    # pair 2: ?/2 = 3/6
    x = MARGIN + 175
    strip(c, x, y - 4, 150, 26, 6, shaded=(0, 1, 2))
    strip(c, x, y - 36, 150, 26, 2, shaded=(0,))
    eq(c, x + 40, y - 100, [("", "2"), " = ", ("3", "6")], size=16)
    # pair 3: ?/3 = 6/9
    x = MARGIN + 360
    rows_rect(c, x, y - 4, 70, 60, 3, 2)
    for j in range(3):
        for i in range(3):
            c.setFillColor(SHADE if j > 0 else white)
            c.rect(x + 80 + i * 23, y - 4 - (j + 1) * 20, 23, 20, fill=1)
    c.setFillColor(black)
    eq(c, x + 40, y - 100, [("", "3"), " = ", ("6", "9")], size=16)
    y -= 140
    y = rule(c, y)
    y = q(c, y, "2.", ["On the number line, use a *red* pencil to divide the whole into *fourths*,",
                       "and label each fraction *above* the line."])
    y = q(c, y, "a.", ["Use a *blue* pencil to divide the whole into *eighths*, and label each fraction",
                       "*below* the line."])
    if S():
        fline(c, MARGIN + 60, y - 50, 400, 8, short=(1, 3, 5, 7),
              above={0: "0/4", 2: "1/4", 4: None, 6: None, 8: "4/4"},
              below={0: "0/8", 1: "1/8", 2: "2/8", 3: None, 4: None, 5: None, 6: None, 7: None, 8: "8/8"})
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 60, y - 106, "Long ticks = fourths (red).  All ticks = eighths (blue).")
    else:
        fline(c, MARGIN + 60, y - 50, 400, 1, below={0: "0", 1: "1"})
    y -= 128
    y = q(c, y, "b.", ["List the fractions that name the same place on the number line above."])
    if S():
        frames(c, MARGIN + 30, y - 4, ["0/4 = 0/8      1/4 = ___/8      2/4 = ___/8",
                                       "3/4 = ___/8      4/4 = ___/8"], bw=34)
    else:
        fr(c, MARGIN + 30, y - 4, "___ = ___     ___ = ___     ___ = ___", bw=46)
    bottom(c, 24, 161)


def p162(c):
    y = top(c, "Lesson 24 Problem Set")
    y = q(c, y, "3.", ["Write two different fractions for the point on the number line. You may use",
                       "halves, thirds, fourths, sixths, or eighths."])
    if S():
        fline(c, MARGIN + 40, y - 40, 300, 6, short=(1, 3, 5), dots=(4,),
              above={0: "0/3", 2: "1/3", 4: None, 6: "3/3"}, below={0: "0/6", 2: "2/6", 4: None, 6: "6/6"})
        fr(c, MARGIN + 380, y - 44, "___/3 = ___/6", bw=30)
        fline(c, MARGIN + 40, y - 130, 300, 4, dots=(2,),
              above={0: "0/2", 2: None, 4: "2/2"}, below={0: "0/4", 1: "1/4", 2: None, 4: "4/4"})
        fr(c, MARGIN + 380, y - 134, "___/2 = ___/4", bw=30)
    else:
        fline(c, MARGIN + 40, y - 40, 300, 3, dots=(2,), below={0: "0", 3: "1"})
        fr(c, MARGIN + 380, y - 44, "___ = ___", bw=40)
        fline(c, MARGIN + 40, y - 130, 300, 4, dots=(2,), below={0: "0", 4: "1"})
        fr(c, MARGIN + 380, y - 134, "___ = ___", bw=40)
    y -= 180
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Name a fraction equal to  ", ("1", "4"), " . Draw a number line to show your thinking."], size=13.5)
    if S():
        two_scale(c, MARGIN + 110, y - 60, 340, 4, 8, "fourths", "eighths",
                  {0: "0/4", 1: "1/4", 2: "2/4", 3: "3/4", 4: "4/4"}, {0: "0/8", 1: "1/8", 2: None, 8: "8/8"})
        fr(c, MARGIN + 30, y - 110, "1/4  =  ___/8", bw=40)
    else:
        draw_box(c, MARGIN + 26, y - 20, W - 2 * MARGIN - 26, 80)
        fr(c, MARGIN + 30, y - 120, "1/4 = ___", bw=50)
    y -= 140
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("5.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Saffron used number lines to find a fraction equal to  ", ("1", "4"),
                           " . Do you agree?"], size=13.5)
    fline(c, MARGIN + 60, y - 44, 210, 3, dots=(1,), below={i: f"{i}/3" for i in range(4)})
    fline(c, MARGIN + 60, y - 100, 280, 4, dots=(1,), below={i: f"{i}/4" for i in range(5)})
    if S():
        frames(c, MARGIN + 30, y - 150, ["I agree / disagree.  The two lines are not the same ___ .",
                                         "1/3 and 1/4 are ___ (equal / not equal)."], bw=60)
    else:
        fr(c, MARGIN + 30, y - 150, "I ___ because ___", bw=110)
    bottom(c, 24, 162)


def p163(c):
    y = top(c, "Lesson 24 Problem Set")
    y = q(c, y, "6.", ["Henry and Maddie are in a pie-eating contest. The pies are cut into thirds or",
                       "sixths. Henry's pie is cut into sixths."])
    eq(c, MARGIN + 26, y, ["Henry ate  ", ("4", "6"), "  of his pie in 1 minute. Maddie's pie is cut into thirds."], size=13.5)
    y = q(c, y - 30, "", ["To tie, what fraction of her pie must Maddie eat? Draw a model or number line,",
                          "then explain."])
    if S():
        c.setFont("Sans-Bold", 12)
        c.drawString(MARGIN + 30, y - 22, "Henry")
        strip(c, MARGIN + 100, y - 4, 360, 36, 6, shaded=range(4), labels="unit")
        c.drawString(MARGIN + 30, y - 72, "Maddie")
        strip(c, MARGIN + 100, y - 54, 360, 36, 3, labels="unit")
        rich_line(c, MARGIN + 100, y - 112, [("Shade Maddie's pie to match Henry's.", False)], 12)
        fr(c, MARGIN + 30, y - 150, "4/6  =  ___/3 .  Maddie must eat  ___/3  of her pie.", bw=40)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 220)
        frames(c, MARGIN + 30, y - 254, ["4/6 = ___", "Maddie must eat ___ of her pie because ___"], bw=70)
    bottom(c, 24, 163)


def p165_mod(c):
    y = top(c, "Lesson 24 Exit Ticket")
    eq(c, MARGIN, y, ["Draw and label two models that show that  ", ("1", "2"), "  is equal to  ", ("2", "4"), " ."], size=14)
    draw_box(c, MARGIN, y - 30, W - 2 * MARGIN, 180, "Model 1")
    draw_box(c, MARGIN, y - 230, W - 2 * MARGIN, 180, "Model 2")
    bottom(c, 24, 165)


def p165_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Shade 1/2 of the top strip. Shade the bottom strip to match."])
        strip(c, MARGIN + 60, y - 4, 340, 32, 2, shaded=(0,), labels="unit")
        strip(c, MARGIN + 60, y - 44, 340, 32, 4, guides=True)
        fr(c, MARGIN + 30, y - 104, "1/2  =  ___/4", bw=40)
        return y - 120
    exit_simplified(c, 24, 165, lesson)


# ================================================================== LESSON 25

def p167(c):
    y = top(c, "Lesson 25 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["The zipper on Robert's jacket is *1* foot long. It breaks. He can only zip it"])
    eq(c, MARGIN, y, [("8", "12"), "  of the way before it gets stuck. Draw a number line to show how far."], size=13.5)
    y -= 34
    y = q(c, y, "a.", ["Divide and label the number line in *thirds*. How far can he zip in thirds?"])
    if S():
        two_scale(c, MARGIN + 110, y - 50, 360, 3, 12, "thirds", "twelfths",
                  {0: "0/3", 1: "1/3", 2: None, 3: "3/3"}, {0: "0/12", 8: "8/12", 12: "12/12"})
        c.circle(MARGIN + 110 + 240, y - 50, 4, fill=1)
        fr(c, MARGIN + 30, y - 104, "8/12  =  ___/3", bw=40)
    else:
        fline(c, MARGIN + 60, y - 50, 400, 12, below={0: "0", 8: "8/12", 12: "1"}, short=())
        fr(c, MARGIN + 30, y - 104, "8/12 = ___ (thirds)", bw=50)
    y -= 140
    y = q(c, y, "b.", ["What fraction of the jacket is *not* zipped? Write it in twelfths and thirds."])
    fr(c, MARGIN + 30, y - 4, ("12/12 − 8/12 = ___/12  =  ___/3" if S() else "Not zipped:  ___ = ___"), bw=40)
    bottom(c, 25, 167)


def bond_and_line(c, y, name, n, given):
    rich_line(c, MARGIN, y - 20, [(name, True)], 12.5)
    parts = [f"1/{n}" if (given or (S() and k == 0)) else "" for k in range(n)]
    bond(c, MARGIN + 140, y - 4, "1", parts, r=13, spread=30)
    if given or S():
        above = {k: f"{k}/{n}" for k in range(n + 1)}
        if not given:
            above = {k: (v if k in (0, 1) else None) for k, v in above.items()}
        fline(c, MARGIN + 250, y - 30, 240, n, above=above, below={0: "0", n: "1"})
    else:
        fline(c, MARGIN + 250, y - 30, 240, 1, below={0: "0", 1: "1"})


def p169(c):
    y = top(c, "Lesson 25 Problem Set")
    y = q(c, y, "1.", ["Complete the number bond for the unit. Partition the number line into that",
                       "unit, and label the fractions. Rename 0 and 1 as fractions. The first is done."])
    for k, (name, n) in enumerate((("Halves", 2), ("Thirds", 3), ("Fourths", 4), ("Fifths", 5))):
        bond_and_line(c, y - 10 - k * 130, name, n, k == 0)
    bottom(c, 25, 169)


def p170(c):
    y = top(c, "Lesson 25 Problem Set")
    y = q(c, y, "2.", ["Circle all the fractions in Problem 1 that are equal to *1*.",
                       "Write them in a number sentence below."])
    eq(c, MARGIN + 30, y - 10, [("2", "2"), "  =  ", ("", "3" if S() else ""), "  =  ", ("", "4" if S() else ""),
                                "  =  ", ("", "5" if S() else "")], size=20)
    y -= 60
    y = rule(c, y)
    y = q(c, y, "3.", ["What pattern do you notice in the fractions that are equal to 1?"])
    if S():
        fr(c, MARGIN + 30, y - 4, "The top number and bottom number are the ___ .", bw=70)
        rich_line(c, MARGIN + 30, y - 32, [("Word bank:  same    different", False)], 12)
        y -= 60
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 70)
        y -= 90
    y = rule(c, y)
    y = q(c, y, "4.", ["Taylor took his little brother to get pizza. Each boy ordered a small pizza.",
                       "Taylor's was cut in *fourths*. His brother's was cut in *thirds*. After they both",
                       "ate *all* of their pizza, the brother said, \"No fair! You got 4 pieces, I got 3.\"",
                       "Do you agree with Taylor's little brother? Why or why not?"])
    if S():
        circle(c, MARGIN + 120, y - 60, 50, 4, shaded=range(4))
        circle(c, MARGIN + 340, y - 60, 50, 3, shaded=range(3))
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(MARGIN + 120, y - 126, "Taylor: 4/4")
        c.drawCentredString(MARGIN + 340, y - 126, "Brother: 3/3")
        frames(c, MARGIN + 30, y - 160, ["4/4 = ___ whole.   3/3 = ___ whole.",
                                         "I agree / disagree.  They both ate ___ whole pizza."], bw=40)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 170)
        fr(c, MARGIN + 30, y - 200, "I ___ because ___", bw=110)
    bottom(c, 25, 170)


def p171_mod(c):
    y = top(c, "Lesson 25 Exit Ticket")
    y = q(c, y, "1.", ["Complete the number bond for the unit. Partition the number line into that",
                       "unit, and label the fractions. Rename 0 and 1 as fractions of the unit."])
    bond_and_line(c, y - 10, "Fourths", 4, False)
    y -= 150
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["How many copies of  ", ("1", "4"), "  make 1 whole? What is the fraction for 1 whole?"],
       size=13.5)
    frames(c, MARGIN + 30, y - 40, ["___ copies of 1/4 make 1 whole.", "1 whole = ___"], bw=50)
    bottom(c, 25, 171)


def p171_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Fill in the bond and the number line for *fourths*."])
        bond(c, MARGIN + 100, y - 10, "1", ["1/4", "", "", ""], r=13, spread=30)
        fline(c, MARGIN + 220, y - 40, 260, 4, above={0: "0/4", 1: "1/4", 2: None, 3: None, 4: None},
              below={0: "0", 4: "1"})
        fr(c, MARGIN + 30, y - 110, "___ copies of 1/4 = 1 whole =  ___/4", bw=40)
        return y - 126
    exit_simplified(c, 25, 171, lesson)


def p173(c):
    y = top(c, "Lesson 25 Template")
    if S():
        rich_line(c, MARGIN, y, [("Fraction pieces: cut on the lines. Each square is 1 whole.", False)], 12.5)
    else:
        rich_line(c, MARGIN, y, [("Fraction pieces", True)], 12.5)
    s = 150
    spots = (("fourths", 4, MARGIN + 70, y - 20), ("halves", 2, MARGIN + 70, y - 200),
             ("sixths", 6, MARGIN + 270, y - 200), ("1 whole", 1, MARGIN + 70, y - 380),
             ("thirds", 3, MARGIN + 270, y - 380))
    for name, n, x, yy in spots:
        if S() and n > 1:
            rect_guides(c, x, yy, s, s, n, 1)
            for k in range(n):
                sfrac(c, x + (k + 0.5) * s / n, yy - s / 2, 1, n, size=10, bold=False)
        else:
            c.setLineWidth(1.5)
            c.rect(x, yy - s, s, s)
            c.setLineWidth(1)
            if S():
                c.setFont("Sans-Bold", 16)
                c.drawCentredString(x + s / 2, yy - s / 2 - 6, "1")
        c.saveState()
        c.translate(x + s + 14, yy - s / 2)
        c.rotate(90)
        c.setFont("Sans", 11)
        c.drawCentredString(0, 0, name)
        c.restoreState()
    bottom(c, 25, 173)


# ================================================================== LESSON 26

def p175(c):
    y = top(c, "Lesson 26 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Lincoln drinks *1 eighth* gallon of milk every morning. How many days will it take",
                     "Lincoln to drink *1* gallon of milk? Use a number line and words to explain."])
    if S():
        fline(c, MARGIN + 60, y - 50, 400, 8, below={0: "0/8", 1: "1/8", 2: "2/8", 3: None, 4: None, 5: None,
                                                     6: None, 7: None, 8: None},
              )
        for k in range(8):
            x0 = MARGIN + 60 + k * 50
            c.arc(x0, y - 70, x0 + 50, y - 20, 20, 140)
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 60, y - 100, "Each jump = 1 day.")
        frames(c, MARGIN + 30, y - 140, ["8 eighths = 1 gallon.", "It takes ___ days to drink 1 gallon."], bw=44)
    else:
        blank_line(c, MARGIN + 60, y - 50, 400)
        frames(c, MARGIN + 30, y - 110, ["1 gallon = ___ eighths", "It takes ___ days because ___"], bw=70)
    bottom(c, 26, 175)


def p177(c):
    y = top(c, "Lesson 26 Problem Set")
    y = q(c, y, "1.", ["Label each model as a fraction in the dotted box. The first one is done for you."])
    if S():
        rich_line(c, MARGIN + 26, y + 2, [("Top: shaded parts.  Bottom: parts in 1 whole.", False)], 11.5)
        y -= 14
    rows_rect(c, MARGIN + 10, y - 4, 26, 50, 1, 1)
    c.setFont("Sans", 10)
    c.drawString(MARGIN + 40, y - 30, "= 1 whole")
    rows3 = [[(1, 3, None, "3/3"), (2, 2, 3, "/2"), (3, 1, None, "/1")],
             [(1, 4, None, "/4"), (2, 2, None, "/2"), (4, 1, None, "/1")],
             [(1, 6, None, "/6"), (2, 3, None, "/3"), (6, 1, None, "/1")]]
    for r, row in enumerate(rows3):
        yy = y - 4 - r * 150 - (0 if r == 0 else 0)
        xs = (MARGIN + 110, MARGIN + 210, MARGIN + 330) if r == 0 else (MARGIN + 30, MARGIN + 150, MARGIN + 290)
        for (k, n, sh, ans), x in zip(row, xs):
            if n == 6:
                for i in range(2):
                    for j in range(3):
                        c.setFillColor(SHADE)
                        c.rect(x + i * 15, yy - (j + 1) * 50 / 3, 15, 50 / 3, fill=1)
                c.setFillColor(black)
                end = x + 30
            else:
                end = wholes(c, x, yy, k, n, shaded=sh)
            brace(c, x, end, yy - 56)
            mid = (x + end) / 2
            if ans == "3/3":
                bigbox(c, mid, yy - 72, "3/3")
            elif S():
                bigbox(c, mid, yy - 72)
                sfrac(c, mid, yy - 94, "", ans[1:], size=13)
            else:
                bigbox(c, mid, yy - 72)
        if r < 2:
            c.setStrokeColor(SOFT)
            c.setDash(6, 3)
            c.line(MARGIN, yy - 132, RIGHT, yy - 132)
            c.setDash()
            c.setStrokeColor(black)
    bottom(c, 26, 177)


def p178(c):
    y = top(c, "Lesson 26 Problem Set")
    y = q(c, y, "2.", ["Fill in the missing whole numbers in the boxes below the line. Rename the whole",
                       "numbers as fractions in the boxes above the line."])
    fline(c, MARGIN + 60, y - 70, 400, 6,
          above={i: (f"{i}/1" if S() and i in (0, 1) else None) for i in range(7)},
          below={i: str(i) for i in range(7)}, size=13)
    above2 = {0: "10/1", 1: "11/1", 2: None, 3: None, 4: "14/1", 5: None, 6: None}
    below2 = {0: None, 1: None, 2: "12", 3: "13", 4: None, 5: "15", 6: "16"}
    if S():
        below2.update({0: "10"})
    fline(c, MARGIN + 60, y - 180, 400, 6, above=above2, below=below2, size=13)
    if S():
        rich_line(c, MARGIN + 30, y - 230, [("A whole number over 1:  3 = 3/1", False)], 12)
    y -= 260
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Explain the difference between  ", ("2", "1"), "  and  ", ("2", "2"),
                           "  with words and pictures."], size=13.5)
    if S():
        wholes(c, MARGIN + 60, y - 30, 2, 1, w=40, h=60, gap=10)
        sfrac(c, MARGIN + 105, y - 110, "2", "1", size=14)
        wholes(c, MARGIN + 300, y - 30, 1, 2, w=40, h=60)
        sfrac(c, MARGIN + 320, y - 110, "2", "2", size=14)
        frames(c, MARGIN + 30, y - 150, ["2/1 = ___ wholes.     2/2 = ___ whole."], bw=40)
    else:
        draw_box(c, MARGIN + 26, y - 26, W - 2 * MARGIN - 26, 120)
        fr(c, MARGIN + 30, y - 176, "2/1 = ___ and 2/2 = ___ because ___", bw=70)
    bottom(c, 26, 178)


def p179_mod(c):
    y = top(c, "Lesson 26 Exit Ticket")
    y = q(c, y, "1.", ["Label the model as a fraction inside the box."])
    rich_line(c, MARGIN + 10, y, [("a.", True)], 13)
    rows_rect(c, MARGIN + 50, y - 10, 40, 30, 1, 1)
    c.setFont("Sans", 10)
    c.drawString(MARGIN + 94, y - 28, "= 1 whole")
    end = wholes(c, MARGIN + 200, y - 10, 5, 1, w=40, h=30, gap=8)
    brace(c, MARGIN + 200, end, y - 46)
    bigbox(c, (MARGIN + 200 + end) / 2, y - 62)
    y -= 150
    rich_line(c, MARGIN + 10, y, [("b.", True)], 13)
    rows_rect(c, MARGIN + 50, y - 10, 30, 60, 1, 1)
    c.drawString(MARGIN + 84, y - 40, "= 1 whole")
    end = wholes(c, MARGIN + 200, y - 10, 3, 3, w=30, h=60, gap=8)
    brace(c, MARGIN + 200, end, y - 76)
    bigbox(c, (MARGIN + 200 + end) / 2, y - 92)
    bottom(c, 26, 179)


def p179_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Each rectangle is 1 whole. Write the fraction."])
        end = wholes(c, MARGIN + 30, y - 6, 5, 1, w=30, h=40, gap=8)
        brace(c, MARGIN + 30, end, y - 52)
        eq(c, MARGIN + 60, y - 100, [("", "1"), " = ___ wholes"], size=15)
        end = wholes(c, MARGIN + 290, y - 6, 3, 3, w=26, h=60, gap=8)
        brace(c, MARGIN + 290, end, y - 72)
        eq(c, MARGIN + 290, y - 120, [("", "3"), " = ___ wholes"], size=15)
        return y - 140
    exit_simplified(c, 26, 179, lesson)


# ================================================================== LESSON 27

def p185(c):
    y = top(c, "Lesson 27 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Antonio works on his project for *3 fourths* hour. His mom says he must spend",
                     "another *1 fourth* hour on it. Draw a number bond and a number line with copies",
                     "of fourths to show how long he works altogether. Write it as a whole number."])
    if S():
        bond(c, MARGIN + 130, y - 14, "", ["1/4", "1/4", "1/4", "1/4"], r=15, spread=40)
        fline(c, MARGIN + 260, y - 50, 220, 4, below={0: "0/4", 1: "1/4", 2: "2/4", 3: "3/4", 4: None},
              above={0: "0", 4: "1 hour"})
        frames(c, MARGIN + 30, y - 130, ["3/4 + 1/4 = ___/4", "4/4 = ___ hour"], bw=44)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 140, "Number bond and number line")
        frames(c, MARGIN + 30, y - 170, ["3/4 + 1/4 = ___", "Antonio works ___ hour altogether."], bw=50)
    bottom(c, 27, 185)


def whole_bonds(c, x, y, whole, n, show):
    """Bond: whole -> copies of n/n."""
    parts = [f"{n}/{n}" if show else ""] * whole
    bond(c, x, y, str(whole), parts, r=15, spread=40)


def p187(c):
    y = top(c, "Lesson 27 Problem Set")
    y = q(c, y, "1.", ["Partition the number line to show the units. Then draw number bonds using",
                       "copies of 1 whole for the circled whole numbers."])
    # halves 0..2
    rich_line(c, MARGIN, y - 24, [("Halves", True)], 12.5)
    fline(c, MARGIN + 80, y - 30, 380, 4 if S() else 2, below={0: "0", 2 if S() else 1: "1", 4 if S() else 2: "2"},
          ticks=True, short=(1, 3) if S() else ())
    xs = (MARGIN + 80, MARGIN + 270, MARGIN + 460)
    for x, w_, given in zip(xs, (0, 1, 2), ("0/2", None, "4/2")):
        fr(c, x - 40, y - 72, f"{w_} = ___ halves", size=11, bw=26)
        eq(c, x - 30, y - 96, [f"{w_} = ", (given.split("/")[0] if given and S() else "", "2")], size=13)
    bond(c, MARGIN + 270, y - 130, "1", ["1/2", "1/2"] if S() else ["", ""], r=15, spread=40)
    bond(c, MARGIN + 450, y - 130, "2", ["2/2", ""], r=15, spread=40)
    y -= 230
    y = rule(c, y)
    rich_line(c, MARGIN, y - 24, [("Thirds", True)], 12.5)
    fline(c, MARGIN + 80, y - 30, 380, 6 if S() else 2, below={0: "2", 3 if S() else 1: "3", 6 if S() else 2: "4"},
          short=(1, 2, 4, 5) if S() else ())
    for x, w_ in zip(xs, (2, 3, 4)):
        fr(c, x - 40, y - 72, f"{w_} = ___ thirds", size=11, bw=26)
        eq(c, x - 30, y - 96, [f"{w_} = ", ("", "3")], size=13)
        bond(c, x if x != MARGIN + 80 else x + 10, y - 130, str(w_), ["3/3" if S() and k == 0 else "" for k in range(w_)],
             r=13, spread=30)
    bottom(c, 27, 187)


def p188(c):
    y = top(c, "Lesson 27 Problem Set")
    y = q(c, y, "2.", ["Write the fractions that name the whole numbers for each unit. The first row is done."])
    x0, cw, rh = MARGIN + 90, 100, 28
    c.setFont("Sans-Bold", 12)
    for k, w_ in enumerate((2, 3, 4)):
        c.drawCentredString(x0 + 100 + k * cw + cw / 2, y - 14, str(w_))
    units = (("Halves", 2), ("Thirds", 3), ("Fourths", 4), ("Sixths", 6))
    for r, (name, n) in enumerate(units):
        yy = y - 22 - r * rh
        c.rect(x0, yy - rh, 100, rh)
        c.setFont("Sans", 12)
        c.drawCentredString(x0 + 50, yy - 19, name)
        for k, w_ in enumerate((2, 3, 4)):
            cx = x0 + 100 + k * cw
            c.rect(cx, yy - rh, cw, rh)
            if r == 0:
                sfrac(c, cx + cw / 2, yy - rh / 2, w_ * n, n, size=9)
            elif S() and k == 0:
                sfrac(c, cx + cw / 2, yy - rh / 2, "", n, size=9)
    if S():
        rich_line(c, x0, y - 148, [("Hint: whole number × bottom number = top number", False)], 11.5)
    y -= 158
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("3.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Sammy uses  ", ("1", "4"), "  meter of wire each day."], size=13.5)
    y = q(c, y - 26, "a.", ["Draw a number line for *1* meter. Partition it to show each day. How many days?"], size=12.5)
    if S():
        fline(c, MARGIN + 60, y - 26, 280, 4, below={0: "0", 1: "1/4", 4: "1 m"})
        fr(c, MARGIN + 370, y - 30, "4/4 → ___ days", size=13, bw=34)
    else:
        blank_line(c, MARGIN + 60, y - 26, 280)
        fr(c, MARGIN + 370, y - 30, "___ days", size=13, bw=40)
    y = q(c, y - 74, "b.", ["How many days will *3* meters of wire last?"], size=12.5)
    fr(c, MARGIN + 340, y + 19, ("3 × 4 = ___ days" if S() else "___ days"), size=13, bw=34)
    y -= 6
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Cindy feeds her dog  ", ("1", "3"), "  pound of food each day."], size=13.5)
    y = q(c, y - 26, "a.", ["Draw a number line for *1* pound. Partition it to show each day."], size=12.5)
    if S():
        fline(c, MARGIN + 60, y - 26, 280, 3, below={0: "0", 1: "1/3", 2: None, 3: "1 lb"})
    else:
        blank_line(c, MARGIN + 60, y - 26, 280)
    y = q(c, y - 74, "b.", ["Draw a line for *4* pounds. After *3* days, how many pounds?"], size=12.5)
    if S():
        fline(c, MARGIN + 60, y - 22, 280, 12, below={0: "0", 3: "1", 6: "2", 9: "3", 12: "4"}, short=(1, 2, 4, 5, 7, 8, 10, 11))
    else:
        blank_line(c, MARGIN + 60, y - 22, 280, right="4")
    fr(c, MARGIN + 370, y - 26, ("3/3 = ___ lb" if S() else "___ lb"), size=13, bw=34)
    y = q(c, y - 64, "c.", ["After *6* days, how many pounds of food has she given her dog?"], size=12.5)
    fr(c, MARGIN + 30, y - 2, ("6 days = 6/3 = ___ pounds" if S() else "___ pounds"), bw=40)
    bottom(c, 27, 188)


def p189_mod(c):
    y = top(c, "Lesson 27 Exit Ticket")
    y = q(c, y, "", ["Irene has *2* yards of fabric."])
    y = q(c, y, "a.", ["Draw a number line to show the total length of Irene's fabric."])
    fline(c, MARGIN + 60, y - 30, 400, 2, below={0: "0", 1: "1", 2: "2"})
    y -= 80
    rich_line(c, MARGIN, y, [("b.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Irene cuts her fabric into pieces  ", ("1", "5"), "  yard long. Show her cuts on the line."],
       size=13.5)
    y -= 50
    rich_line(c, MARGIN, y, [("c.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["How many  ", ("1", "5"), "  yard pieces does she cut? Use number bonds with copies of wholes."],
       size=13.5)
    draw_box(c, MARGIN + 26, y - 26, W - 2 * MARGIN - 26, 120)
    fr(c, MARGIN + 30, y - 176, "She cuts ___ pieces.   2 = ___/5", bw=44)
    bottom(c, 27, 189)


def p189_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Irene cuts *2* yards of fabric into pieces 1/5 yard long."])
        fline(c, MARGIN + 60, y - 30, 400, 10, below={0: "0", 5: "1", 10: "2"}, above={0: "0/5", 5: "5/5", 10: None})
        bond(c, MARGIN + 120, y - 80, "2", ["5/5", ""], r=15, spread=44)
        fr(c, MARGIN + 220, y - 110, "She cuts ___ pieces.  2 = ___/5", bw=36)
        return y - 150
    exit_simplified(c, 27, 189, lesson)


# ================================================================== LESSON 28

def p191(c):
    y = top(c, "Lesson 28 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["The branch of a tree is *2* meters long. Monica chops it for firewood."])
    eq(c, MARGIN, y, ["She cuts pieces  ", ("1", "6"), "  meter long. Draw a number line for the branch."], size=13.5)
    y = q(c, y - 26, "", ["Partition and label each of Monica's cuts."])
    if S():
        fline(c, MARGIN + 50, y - 40, 420, 12, below={0: "0", 6: "1", 12: "2"},
              above={0: "0/6", 1: "1/6", 2: "2/6", 6: "6/6", 12: None}, size=10)
    else:
        fline(c, MARGIN + 50, y - 40, 420, 2, below={0: "0", 1: "1", 2: "2"})
    y -= 100
    y = q(c, y, "a.", ["How many pieces does Monica have altogether?"])
    fr(c, MARGIN + 30, y - 4, ("6 pieces in each meter.  6 + 6 = ___ pieces" if S() else "___ pieces"), bw=40)
    y -= 50
    y = q(c, y, "b.", ["Write *2* equivalent fractions for the total length of the branch."])
    fr(c, MARGIN + 30, y - 4, ("2 =  ___/6  =  ___/1" if S() else "___ = ___"), bw=44)
    bottom(c, 28, 191)


def p193(c):
    y = top(c, "Lesson 28 Problem Set")
    y = q(c, y, "1.", ["Use the pictures to model equivalent fractions. Fill in the blanks."])
    L, R = MARGIN + 10, MARGIN + 270
    strip(c, L, y - 4, 210, 24, 6, shaded=range(4) if S() else ())
    strip(c, L, y - 38, 210, 24, 3, shaded=range(2) if S() else (), guides=False)
    strip(c, R, y - 4, 210, 24, 2, shaded=(0,) if S() else ())
    strip(c, R, y - 38, 210, 24, 8, shaded=range(4) if S() else ())
    c.setStrokeColor(SOFT)
    c.line(MARGIN + 250, y, MARGIN + 250, y - 330)
    c.setStrokeColor(black)
    fr(c, L, y - 90, "4 sixths = ___ thirds", size=12.5, bw=34)
    eq(c, L + 60, y - 120, [("4", "6"), " = ", ("", "3")], size=14)
    fr(c, R, y - 90, "1 half = ___ eighths", size=12.5, bw=34)
    eq(c, R + 60, y - 120, [("1", "2"), " = ", ("", "8")], size=14)
    c.setFont("Sans", 10.5)
    c.drawString(L, y - 150, "The whole stays the same.")
    c.drawString(R, y - 150, "The whole stays the same.")
    qs = (("Fewer equal parts: size of parts?", "More equal parts: size of parts?"),
          ("Bigger parts: number of parts?", "Smaller parts: number of parts?"))
    for k, (a, b) in enumerate(qs):
        yy = y - 180 - k * 70
        c.setFont("Sans", 10.5)
        c.drawString(L, yy, a)
        c.drawString(R, yy, b)
        if S():
            c.drawString(L, yy - 34, "bigger / smaller" if k == 0 else "more / fewer")
            c.drawString(R, yy - 34, "bigger / smaller" if k == 0 else "more / fewer")
            c.drawString(L + 130, yy - 34, "(circle)")
        else:
            c.line(L, yy - 34, L + 210, yy - 34)
            c.line(R, yy - 34, R + 210, yy - 34)
    y -= 340
    y = rule(c, y)
    y = q(c, y, "2.", ["*6* friends share *3* same-size chocolate bars. Bar 1 is cut into *2* parts, bar 2",
                       "into *4* parts, bar 3 into *6* parts. How can they share equally without breaking",
                       "any pieces?"], size=12.5)
    for k, n in enumerate((2, 4, 6)):
        strip(c, MARGIN + 20, y - 4 - k * 36, 200, 28, n if S() else 1)
    if S():
        frames(c, MARGIN + 250, y - 14, ["Each friend gets 1/2 bar.", "Bar 1: ___ piece each", "Bar 2: ___ pieces each",
                                         "Bar 3: ___ pieces each"], gap=26, size=12, bw=26)
    else:
        draw_box(c, MARGIN + 240, y - 2, RIGHT - MARGIN - 240, 104)
    bottom(c, 28, 193)


def p194(c):
    y = top(c, "Lesson 28 Problem Set")
    y = q(c, y, "3.", ["When the whole is the same, why does it take *6* copies of *1 eighth* to equal",
                       "*3* copies of *1 fourth*? Draw a model to support your answer."])
    if S():
        strip(c, MARGIN + 80, y - 4, 360, 28, 4, shaded=range(3), labels="unit")
        strip(c, MARGIN + 80, y - 38, 360, 28, 8, shaded=range(6), labels="unit")
        fr(c, MARGIN + 30, y - 94, "1 fourth = ___ eighths, so 3 fourths = ___ eighths.", bw=36)
        y -= 120
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 110)
        y -= 130
    y = rule(c, y)
    y = q(c, y, "4.", ["When the whole is the same, how many *sixths* does it take to equal *1 third*?",
                       "Draw a model to support your answer."])
    if S():
        strip(c, MARGIN + 80, y - 4, 360, 28, 3, shaded=(0,), labels="unit")
        strip(c, MARGIN + 80, y - 38, 360, 28, 6, labels="unit")
        fr(c, MARGIN + 30, y - 94, "1/3  =  ___/6", bw=40)
        y -= 120
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 110)
        y -= 130
    y = rule(c, y)
    y = q(c, y, "5.", ["A magic wand *doubles* the number of equal parts but keeps the whole the same.",
                       "Draw what happens to a rectangle cut in *fourths* after you tap it. Explain."])
    rect_guides(c, MARGIN + 40, y - 4, 180, 70, 4, 1) if S() else strip(c, MARGIN + 40, y - 4, 180, 70, 4)
    c.setFont("Sans-Bold", 20)
    c.drawCentredString(MARGIN + 252, y - 46, "→")
    if S():
        rect_guides(c, MARGIN + 290, y - 4, 180, 70, 8, 1)
        frames(c, MARGIN + 30, y - 104, ["4 fourths → ___ eighths.   1/4 = ___/8",
                                         "The parts got ___ (bigger / smaller)."], bw=40)
    else:
        c.setLineWidth(1.5)
        c.rect(MARGIN + 290, y - 74, 180, 70)
        c.setLineWidth(1)
        fr(c, MARGIN + 30, y - 104, "What happened: ___", bw=200)
    bottom(c, 28, 194)


def p195_mod(c):
    y = top(c, "Lesson 28 Exit Ticket")
    y = q(c, y, "1.", ["Solve.   2 thirds is equal to ___ twelfths."])
    eq(c, MARGIN + 60, y - 14, [("2", "3"), " = ", ("", "12")], size=18)
    y -= 60
    y = q(c, y, "2.", ["Draw and label two models that show the fractions in Problem 1."])
    draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 180)
    y -= 210
    y = q(c, y, "3.", ["Use words to explain why the two fractions in Problem 1 are equal."])
    fr(c, MARGIN + 30, y - 6, "They are equal because ___", bw=200)
    bottom(c, 28, 195)


def p195_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["2 thirds is equal to ___ twelfths."])
        strip(c, MARGIN + 60, y - 4, 360, 28, 3, shaded=(0, 1), labels="unit")
        strip(c, MARGIN + 60, y - 38, 360, 28, 12, guides=False)
        eq(c, MARGIN + 60, y - 96, [("2", "3"), " = ", ("", "12")], size=17)
        return y - 120
    exit_simplified(c, 28, 195, lesson)


# ================================================================== LESSON 29

def p197(c):
    y = top(c, "Lesson 29 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["LaTonya has *2* equal-size hot dogs. She cut the first into *thirds*. Later, she cut",
                     "the second to make *double* the number of pieces. Draw a model of her hot dogs."])
    if S():
        c.setFont("Sans-Bold", 12)
        c.drawString(MARGIN + 10, y - 26, "1st")
        strip(c, MARGIN + 60, y - 6, 380, 32, 3, labels="unit")
        c.drawString(MARGIN + 10, y - 70, "2nd")
        strip(c, MARGIN + 60, y - 50, 380, 32, 6, guides=True)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 100)
    y -= 120
    y = q(c, y, "a.", ["How many pieces is the second hot dog cut into?"])
    fr(c, MARGIN + 30, y - 4, ("3 × 2 = ___ pieces" if S() else "___ pieces"), bw=40)
    y -= 46
    rich_line(c, MARGIN, y, [("b.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["If she wants to eat  ", ("2", "3"), "  of the second hot dog, how many pieces should she eat?"],
       size=13.5)
    fr(c, MARGIN + 30, y - 40, ("2/3  =  ___/6 → ___ pieces" if S() else "___ pieces"), bw=40)
    bottom(c, 29, 197)


def p199(c):
    y = top(c, "Lesson 29 Problem Set")
    y = q(c, y, "", ["Shade the models to compare the fractions. Circle the *larger* fraction."])
    if S():
        rich_line(c, MARGIN, y, [("Same top number?  Fewer parts in the whole → bigger pieces.", False)], 12)
        y -= 20
    probs = (("2 fifths", 5, "2 thirds", 3), ("2 tenths", 10, "2 eighths", 8), ("3 fourths", 4, "3 eighths", 8),
             ("4 eighths", 8, "4 sixths", 6), ("3 thirds", 3, "3 sixths", 6))
    for k, (a, na, b, nb) in enumerate(probs):
        yy = y - k * 98
        rich_line(c, MARGIN, yy - 14, [(f"{k + 1}.", True)], 13)
        compare_rows(c, MARGIN + 30, yy - 2, [(a, na, 0), (b, nb, 0)], w=330, h=26, gap=34, size=12.5)
    bottom(c, 29, 199)


def p200(c):
    y = top(c, "Lesson 29 Problem Set")
    y = q(c, y, "6.", ["Leslie and Kelly each buy a half-liter bottle of water. Leslie drinks *3 fourths*",
                       "of hers. Kelly drinks *3 fifths* of hers. Who drinks the *least*? Draw a picture."], size=12.5)
    if S():
        compare_rows(c, MARGIN + 30, y - 2, [("Leslie 3/4", 4, 3), ("Kelly 3/5", 5, 3)], w=320)
        fr(c, MARGIN + 30, y - 76, "___ drinks the least.", bw=70)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 80)
        fr(c, MARGIN + 30, y - 104, "___ drinks the least because ___", bw=80)
    y -= 130
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("7.", True)], 13)
    eq(c, MARGIN + 26, y, ["Becky fills  ", ("2", "3"), "  of her piggy bank. Malory fills  ", ("2", "4"),
                           "  of hers (same banks)."], size=12.5)
    y = q(c, y - 26, "", ["Whose bank has more pennies? Draw a picture."], size=12.5)
    if S():
        compare_rows(c, MARGIN + 30, y - 2, [("Becky 2/3", 3, 0), ("Malory 2/4", 4, 0)], w=320)
        fr(c, MARGIN + 30, y - 76, "Shade.  ___ has more pennies.", bw=70)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 80)
        fr(c, MARGIN + 30, y - 104, "___ has more because ___", bw=80)
    y -= 130
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("8.", True)], 13)
    eq(c, MARGIN + 26, y, ["Doll A is  ", ("2", "4"), " ft, Doll B is  ", ("2", "6"), " ft, Doll C is  ", ("2", "3"),
                           " ft tall."], size=12.5)
    y = q(c, y - 26, "", ["Put them in order from *shortest* to *tallest*. Draw a picture."], size=12.5)
    if S():
        compare_rows(c, MARGIN + 30, y - 2, [("A  2/4", 4, 2), ("B  2/6", 6, 2), ("C  2/3", 3, 2)], w=320, gap=28)
        fr(c, MARGIN + 30, y - 100, "shortest: Doll ___ ,  Doll ___ ,  Doll ___ :tallest", bw=30)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 80)
        fr(c, MARGIN + 30, y - 104, "shortest: ___ , ___ , ___ :tallest", bw=50)
    bottom(c, 29, 200)


def p201_mod(c):
    y = top(c, "Lesson 29 Exit Ticket")
    y = q(c, y, "1.", ["Shade the models to compare the fractions."])
    compare_rows(c, MARGIN + 30, y - 2, [("2 thirds", 3, 0), ("2 eighths", 8, 0)], w=330, h=26, gap=34)
    y -= 84
    y = q(c, y, "", ["Which is larger, 2 thirds or 2 eighths? Why? Use words to explain."])
    fr(c, MARGIN + 30, y - 4, "___ is larger because ___", bw=110)
    y -= 50
    y = q(c, y, "2.", ["Draw a model for each fraction. Circle the *smaller* fraction."])
    for k, t in enumerate(("3 sevenths", "3 fourths")):
        c.setFont("Sans", 12.5)
        c.drawString(MARGIN + 30, y - 24 - k * 70, t)
        draw_box(c, MARGIN + 120, y - 4 - k * 70, 360, 50)
    bottom(c, 29, 201)


def p201_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Shade 2 parts of each. Circle the larger fraction."])
        compare_rows(c, MARGIN + 30, y - 2, [("2 thirds", 3, 0), ("2 eighths", 8, 0)], w=330, h=26, gap=34)
        fr(c, MARGIN + 30, y - 88, "___ is larger. Its pieces are ___ (bigger / smaller).", bw=60)
        return y - 104
    exit_simplified(c, 29, 201, lesson)


# ================================================================== LESSON 30

def p203(c):
    y = top(c, "Lesson 30 Application Problem")
    y = rwd(c, y)
    eq(c, MARGIN, y, ["Gina is making a quilt. She has  ", ("1", "2"), " yard brown fabric and  ", ("1", "4"),
                      " yard green fabric."], size=13.5)
    y = q(c, y - 28, "", ["Both pieces have the same width. Draw a model. Which color does she have more of?"])
    if S():
        compare_rows(c, MARGIN + 30, y - 4, [("brown 1/2", 2, 1), ("green 1/4", 4, 1)], w=330, h=30, gap=42)
        fr(c, MARGIN + 30, y - 110, "She has more ___ fabric.   1/2 ○ 1/4 :  ___", bw=60)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 150)
        fr(c, MARGIN + 30, y - 180, "She has more ___ fabric because ___", bw=80)
    bottom(c, 30, 203)


def p205(c):
    y = top(c, "Lesson 30 Problem Set")
    y = q(c, y, "", ["For Problems 1 and 2, circle the *larger* fraction."])
    if S():
        rich_line(c, MARGIN, y, [("Same bottom number → same-size parts. More shaded parts = larger.", False)], 11.5)
        y -= 20
    for k, rows in enumerate(([("1 fourth", 4, 1), ("3 fourths", 4, 3)], [("4 sixths", 6, 4), ("2 sixths", 6, 2)])):
        rich_line(c, MARGIN, y - 14, [(f"{k + 1}.", True)], 13)
        compare_rows(c, MARGIN + 30, y - 2, rows, w=330, h=24, gap=30)
        y -= 74
    y = rule(c, y + 6)
    y = q(c, y, "", ["For Problems 3–5, shade the models. Then circle the *smaller* fraction."])
    for k, rows in enumerate(([("5 eighths", 8, 0), ("4 eighths", 8, 0)], [("2 thirds", 3, 0), ("3 thirds", 3, 0)],
                              [("4 fifths", 5, 0), ("0 fifths", 5, 0)])):
        rich_line(c, MARGIN, y - 14, [(f"{k + 3}.", True)], 13)
        compare_rows(c, MARGIN + 30, y - 2, rows, w=330, h=24, gap=30)
        y -= 74
    bottom(c, 30, 205)


def p206(c):
    y = top(c, "Lesson 30 Problem Set")
    y = q(c, y, "", ["For Problems 6 and 7, partition and shade the models. Circle the *larger* fraction."])
    for k, rows in enumerate(([("2 fourths", 4, 0), ("3 fourths", 4, 0)], [("7 eighths", 8, 0), ("3 eighths", 8, 0)])):
        rich_line(c, MARGIN, y - 14, [(f"{k + 6}.", True)], 13)
        for j, (t, n, _) in enumerate(rows):
            yy = y - 2 - j * 30
            c.setFont("Sans", 12)
            c.drawString(MARGIN + 30, yy - 16, t)
            strip(c, MARGIN + 120, yy, 330, 24, n, guides=True) if S() else strip(c, MARGIN + 120, yy, 330, 24, 1)
        y -= 74
    y = rule(c, y + 6)
    y = q(c, y, "8.", ["A zookeeper has two same-size buckets of bird food. She gives *4 sixths* of one",
                       "bucket to the eagles and *5 sixths* of the other to the hawks. Which birds get more?"],
          size=12.5)
    if S():
        compare_rows(c, MARGIN + 30, y - 2, [("eagles 4/6", 6, 4), ("hawks 5/6", 6, 5)], w=320)
        fr(c, MARGIN + 30, y - 74, "The ___ get more food.  4/6 ○ 5/6 : ___", bw=60)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 60, "a. Model")
        fr(c, MARGIN + 30, y - 86, "b. The ___ get more food because ___", bw=70)
    y -= 110
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("9.", True)], 12.5)
    eq(c, MARGIN + 26, y, ["A puppy plays for  ", ("2", "8"), "  hour. He sleeps for  ", ("4", "8"),
                           "  hour. More time playing or sleeping?"], size=12.5)
    y -= 26
    if S():
        compare_rows(c, MARGIN + 30, y - 2, [("plays 2/8", 8, 2), ("sleeps 4/8", 8, 4)], w=320)
        fr(c, MARGIN + 30, y - 74, "The puppy spends more time ___ .", bw=80)
    else:
        draw_box(c, MARGIN + 26, y - 2, W - 2 * MARGIN - 26, 60, "a. Model")
        fr(c, MARGIN + 30, y - 86, "b. The puppy spends more time ___", bw=80)
    bottom(c, 30, 206)


def p207(c):
    y = top(c, "Lesson 30 Problem Set")
    rich_line(c, MARGIN, y, [("10.", True)], 13.5)
    eq(c, MARGIN + 30, y, ["Debbie walks  ", ("2", "3"), "  mile to the park. Ashley walks  ", ("3", "3"),
                           "  mile to the park."], size=13.5)
    y = q(c, y - 28, "", ["Who has a shorter walk, Debbie or Ashley?"])
    y = q(c, y, "a.", ["Draw a model to compare the distances walked."])
    if S():
        compare_rows(c, MARGIN + 30, y - 4, [("Debbie 2/3", 3, 0), ("Ashley 3/3", 3, 0)], w=330, h=30, gap=40)
        rich_line(c, MARGIN + 30, y - 96, [("Shade each model.", False)], 12)
        y -= 130
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 160)
        y -= 190
    y = q(c, y, "b.", ["Write a solution statement."])
    fr(c, MARGIN + 30, y - 4, ("___ has a shorter walk.  2/3 ○ 3/3 : ___" if S() else "___ has a shorter walk because ___"),
       bw=70)
    bottom(c, 30, 207)


def p209_mod(c):
    y = top(c, "Lesson 30 Exit Ticket")
    y = q(c, y, "1.", ["Shade the models to compare the fractions."])
    compare_rows(c, MARGIN + 30, y - 2, [("7 eighths", 8, 0), ("6 eighths", 8, 0)], w=330, h=26, gap=34)
    y -= 84
    y = q(c, y, "2.", ["Which is larger, 7 eighths or 6 eighths? Why? Use words to explain."])
    fr(c, MARGIN + 30, y - 4, "___ is larger because ___", bw=110)
    y -= 50
    y = q(c, y, "3.", ["Draw a model for each fraction. Circle the *smaller* fraction."])
    for k, t in enumerate(("a. 3 sixths", "b. 5 sixths")):
        c.setFont("Sans", 12.5)
        c.drawString(MARGIN + 30, y - 24 - k * 70, t)
        draw_box(c, MARGIN + 120, y - 4 - k * 70, 360, 50)
    bottom(c, 30, 209)


def p209_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Shade the models. Circle the larger fraction."])
        compare_rows(c, MARGIN + 30, y - 2, [("7 eighths", 8, 0), ("6 eighths", 8, 0)], w=330, h=26, gap=34)
        fr(c, MARGIN + 30, y - 88, "___ eighths is larger. It has ___ (more / fewer) parts.", bw=50)
        return y - 104
    exit_simplified(c, 30, 209, lesson)


# ================================================================== LESSON 31

def p211(c):
    y = top(c, "Lesson 31 Application Problem")
    y = rwd(c, y)
    eq(c, MARGIN, y, ["Catherine and Diana buy matching scrapbooks. Catherine decorates  ", ("5", "9"),
                      "  of the pages."], size=13.5)
    eq(c, MARGIN, y - 30, ["Diana decorates  ", ("5", "6"), "  of the pages. Who has decorated more pages?"], size=13.5)
    y = q(c, y - 58, "", ["Draw a picture to support your answer."])
    if S():
        compare_rows(c, MARGIN + 30, y - 4, [("Catherine 5/9", 9, 5), ("Diana 5/6", 6, 5)], w=320, h=30, gap=42)
        rich_line(c, MARGIN + 30, y - 100, [("Same top number → the one with fewer parts has bigger pieces.", False)], 12)
        fr(c, MARGIN + 30, y - 140, "___ decorated more pages.   5/9 ○ 5/6 : ___", bw=70)
    else:
        draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 170)
        fr(c, MARGIN + 30, y - 200, "___ decorated more pages because ___", bw=80)
    bottom(c, 31, 211)


# ================================================================== build

PAGES = [p137, p139, p140, (p141_mod, p141_simp),
         p145, p146, p147, (p149_mod, p149_simp),
         p153, p154, p155, p156, (p157_mod, p157_simp),
         p159, p161, p162, p163, (p165_mod, p165_simp),
         p167, p169, p170, (p171_mod, p171_simp), p173,
         p175, p177, p178, (p179_mod, p179_simp),
         p185, p187, p188, (p189_mod, p189_simp),
         p191, p193, p194, (p195_mod, p195_simp),
         p197, p199, p200, (p201_mod, p201_simp),
         p203, p205, p206, p207, (p209_mod, p209_simp),
         p211]


def build(simp, out):
    M.simp = simp
    c = canvas.Canvas(out, pagesize=letter)
    c.setTitle(f"Grade 3 Module 5 Lessons 21-31 – {'Simplified' if simp else 'Modified'}")
    for p in PAGES:
        f = (p[1] if simp else p[0]) if isinstance(p, tuple) else p
        f(c)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    build(False, "G3_M5_L21-31_Modified.pdf")
    build(True, "G3_M5_L21-31_Simplified.pdf")
