"""Grade 3 Module 5 (Fractions as Numbers on the Number Line), Lessons 1-10: MODIFIED and SIMPLIFIED.

MODIFIED   = every book problem, same page numbers, problem numbers and letters; sentence frames,
             fraction pictures and number lines that set up the problem.
SIMPLIFIED = same class pages; students write what the class is doing, with pictures already cut into
             equal parts and frames partly filled. Every EXIT TICKET is scaled down to 1 lesson problem +
             a 6-problem LEARNING CHECK: 1 add with regrouping, 1 subtract with regrouping (3-digit),
             2 multiplication, 2 division (with pictures), and a score box.

Run: python3 module5_lessons1_10.py  ->  G3_M5_L1-10_Modified.pdf, G3_M5_L1-10_Simplified.pdf
"""
import math

from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from build_module2 import MARGIN, W, footer, header, rich_line
from fraction_kit import (GUIDE, LIGHT, SHADE, _poly, beaker, big_tri9, bond, cells, circle, eq, hexagon, numline,
                          rgrid, rhombus, sfrac, strip, tri_down_row, tri_row, x_square)
from modified_test_kit import SOFT, dot_groups
from module4_lessons1_8 import M, do, dot_array, fr, frames, parts, q, rule, rwd
from test_builder import fill
from topic_e_simple import column

CM = 28.35
INCH = 72.0

OBJ = {1: "Partition a whole into equal parts; identify and count unit fractions using concrete models.",
       2: "Partition a whole into equal parts; count unit fractions by folding fraction strips.",
       3: "Partition a whole into equal parts; identify and count unit fractions by drawing area models.",
       4: "Represent and identify fractional parts of different wholes.",
       5: "Recognize that equal parts of an identical rectangle can have different shapes.",
       6: "Represent fractions with concrete objects, pictorial models, strip diagrams, and number lines.",
       7: "Partition a whole into equal parts and identify the unit fraction numerically.",
       8: "Build non-unit fractions less than one whole from unit fractions.",
       9: "Identify and represent shaded and non-shaded parts of one whole as fractions.",
       10: "Represent parts of one whole as fractions with number bonds."}


def top(c, title):
    return header(c, title, suffix=" (Simplified)" if M.simp else " (Modified)", unit="3 • 5")


def bottom(c, lesson, page):
    footer(c, lesson, OBJ[lesson] if len(OBJ[lesson]) < 95 else OBJ[lesson][:92] + "…", page)


def S():
    return M.simp


def draw_box(c, x, y, w, h, label=None):
    """Light drawing space."""
    c.setStrokeColor(SOFT)
    c.roundRect(x, y - h, w, h, 6)
    c.setStrokeColor(black)
    if label:
        c.setFont("Sans", 10)
        c.setFillColor(GUIDE)
        c.drawString(x + 6, y - 12, label)
        c.setFillColor(black)


def word_bank(c, x, y, words, size=13):
    rich_line(c, x, y, [("Word bank:  ", True), ("    ".join(words), False)], size)
    return y - 26


def rect_guides(c, x, y, w, h, cols=1, rows=1, shade=()):
    """Rectangle with light dashed guide lines (Simplified: trace the lines)."""
    k = 0
    for j in range(rows):
        for i in range(cols):
            if k in shade:
                c.setFillColor(LIGHT)
                c.rect(x + i * w / cols, y - (j + 1) * h / rows, w / cols, h / rows, stroke=0, fill=1)
            k += 1
    c.setFillColor(black)
    c.setStrokeColor(GUIDE)
    c.setDash(3, 3)
    for i in range(1, cols):
        c.line(x + i * w / cols, y, x + i * w / cols, y - h)
    for j in range(1, rows):
        c.line(x, y - j * h / rows, x + w, y - j * h / rows)
    c.setDash()
    c.setStrokeColor(black)
    c.setLineWidth(1.5)
    c.rect(x, y - h, w, h)
    c.setLineWidth(1)


# ------------------------------------------------------------------ LEARNING CHECK (Simplified exit tickets)

LC = {
    1: ([256, 137], [534, 218], (3, 4), (2, 5), (12, 4), (10, 2)),
    2: ([348, 225], [643, 327], (4, 3), (3, 5), (15, 3), (8, 4)),
    3: ([167, 246], [425, 182], (2, 6), (4, 4), (16, 4), (18, 3)),
    4: ([459, 128], [712, 358], (5, 2), (3, 6), (20, 5), (12, 2)),
    5: ([385, 247], [600, 245], (3, 5), (2, 7), (21, 3), (14, 2)),
    6: ([276, 319], [531, 264], (4, 5), (5, 3), (24, 6), (15, 5)),
    7: ([538, 195], [804, 356], (3, 6), (4, 3), (18, 2), (20, 4)),
    8: ([447, 286], [912, 475], (2, 8), (3, 4), (16, 2), (24, 3)),
    9: ([359, 463], [650, 283], (5, 4), (2, 9), (25, 5), (27, 3)),
    10: ([628, 174], [703, 426], (3, 7), (4, 5), (28, 4), (30, 5)),
}


def groups_pic(c, x, y, g, per):
    """Equal groups (rings of dots). Returns bottom y."""
    dot_groups(c, x, y, g, per, r=3.6, gap=8.5, group_gap=8)
    return y - ((per + 2) // 3) * 8.5 - 6


def learning_check(c, y, lesson):
    add, sub, (ar, ac), (mg, mp), (d1t, d1g), (d2t, d2g) = LC[lesson]
    c.setFillColor(HexColor("#333333"))
    c.roundRect(MARGIN, y - 6, W - 2 * MARGIN, 24, 6, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Sans-Bold", 14)
    c.drawString(MARGIN + 10, y, "Learning Check")
    c.setFont("Sans", 11)
    c.drawRightString(W - MARGIN - 10, y, "Line up the places. Regroup in the little box.")
    c.setFillColor(black)
    y -= 26
    # row 1: 1 add, 2 subtract, 3 multiply (array)
    for k, (nums, op) in enumerate(((add, "+"), (sub, "−"))):
        x = MARGIN + 8 + k * 140
        c.setFont("Sans-Bold", 13)
        c.drawString(x - 6, y - 14, str(k + 1))
        column(c, x + 14, y, nums, op, cw=28, places=3)
    x3 = MARGIN + 300
    c.setFont("Sans-Bold", 13)
    c.drawString(x3, y - 14, "3")
    bot = dot_array(c, x3 + 26, y - 10, ar, ac, gap=14, r=4.3)
    fill(c, x3 + 26 + ac * 14 + 8, y - 14, f"{ar} rows of {ac}", size=13)
    fill(c, x3 + 26, bot - 24, f"{ar} × {ac} = ___", size=16, bw=40)
    y -= 132
    # row 2: 4 multiply (equal groups), 5 and 6 divide (equal groups)
    items = [("4", mg, mp, f"{mg} groups of {mp}", f"{mg} × {mp} = ___"),
             ("5", d1g, d1t // d1g, f"{d1t} in {d1g} equal groups", f"{d1t} ÷ {d1g} = ___"),
             ("6", d2g, d2t // d2g, f"{d2t} in {d2g} equal groups", f"{d2t} ÷ {d2g} = ___")]
    def groups_item(x, y, num, g, per, cap, sent):
        c.setFont("Sans-Bold", 13)
        c.drawString(x, y, num)
        dot_groups(c, x + 26, y + 2, g, per, r=4.2, gap=10.5, group_gap=9)
        b = y + 2 - ((per + 2) // 3) * 10.5 - 8
        fill(c, x + 26, b - 14, cap, size=10, bold=False)
        fill(c, x + 26, b - 38, sent, size=16, bw=38)
        return b - 38
    lo = min(groups_item(MARGIN + 4, y, *items[0]), groups_item(MARGIN + 265, y, *items[1]))
    y = lo - 30
    groups_item(MARGIN + 4, y, *items[2])
    bx = MARGIN + 265
    c.setLineWidth(1.5)
    c.roundRect(bx, y - 40, 250, 36, 8)
    c.setLineWidth(1)
    fill(c, bx + 14, y - 27, "Score:  ___ / 6  =  ___ %", size=15, bw=36)
    rich_line(c, bx + 14, y - 56, [("Goal: 4 or more correct (60%)", False)], 11)


def exit_simplified(c, lesson, page, lesson_problem):
    y = top(c, f"Lesson {lesson} Exit Ticket")
    y = lesson_problem(c, y)
    learning_check(c, min(y - 6, 420), lesson)
    bottom(c, lesson, page)


# ================================================================== LESSON 1

def p3(c):
    y = top(c, "Lesson 1 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Measure the length of your math book using a ruler.",
                     "Your teacher will tell you whether to measure in inches or centimeters."])
    x = MARGIN + 30
    c.setFillColor(SHADE)
    c.rect(x, y - 30, INCH, 18, fill=1)
    c.rect(x, y - 70, CM, 18, fill=1)
    c.setFillColor(black)
    rich_line(c, x + INCH + 10, y - 26, [("1 inch", True)], 13)
    rich_line(c, x + CM + 10, y - 66, [("1 centimeter", True)], 13)
    y -= 100
    y = q(c, y, "a.", ["Which is a larger unit, an inch or a centimeter?"])
    fr(c, MARGIN + 30, y - 6, "Circle:   inch   /   centimeter" if S() else "The ___ is the larger unit.", bw=110)
    y -= 60
    y = q(c, y, "b.", ["Which gives a *greater number* when measuring the math book,", "inches or centimeters?"])
    if S():
        frames(c, MARGIN + 30, y - 6, ["Small units → more of them fit.", "Circle:   inches   /   centimeters"])
    else:
        frames(c, MARGIN + 30, y - 6, ["My book is about ___ inches or ___ centimeters.",
                                       "___ give a greater number because the unit is ___."], bw=70)
    bottom(c, 1, 3)


def measure_table(c, x, y, rows=2):
    heads = ["Item", "Inches", "Centimeters"]
    cw = [200, 120, 140]
    xx = x
    for h, w in zip(heads, cw):
        c.setFillColor(LIGHT)
        c.rect(xx, y - 28, w, 28, fill=1)
        c.setFillColor(black)
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(xx + w / 2, y - 19, h)
        xx += w
    for r in range(rows):
        xx = x
        for w in cw:
            c.rect(xx, y - 28 - (r + 1) * 34, w, 34)
            xx += w
    return y - 28 - rows * 34


def p4(c):
    y = top(c, "Lesson 1 Application Problem")
    y = q(c, y, "c.", ["Measure at least *2* different items with your partner, again using different units.",
                       "What do you notice?"])
    y = measure_table(c, MARGIN + 10, y - 4) - 30
    fr(c, MARGIN + 10, y, "The centimeter number is  bigger  /  smaller." if S() else
       "I notice the ___ number is always bigger because ___", bw=110)
    y -= 50
    y = rule(c, y)
    y = q(c, y, "d.", ["Trade units with your partner. Measure the items again."])
    y = measure_table(c, MARGIN + 10, y - 4) - 30
    fr(c, MARGIN + 10, y, "Same item:  more centimeters  /  more inches" if S() else
       "Did the numbers change? ___   Why? ___", bw=100)
    bottom(c, 1, 4)


def p5(c):
    y = top(c, "Lesson 1 Problem Set")
    y = q(c, y, "1.", ["A beaker is full when the liquid reaches the fill line near the top.",
                       "Shade to show the amount of water. The first one is done for you."])
    for k, (lev, lab, t) in enumerate(((0.5, "1 half", 2), (0, "1 fourth", 4), (0, "1 third", 3))):
        beaker(c, MARGIN + 50 + k * 160, y - 14, 70, 120, level=lev, ticks=t if S() else 0, label=lab)
    y -= 14 + 120 + 40
    if S():
        rich_line(c, MARGIN, y, [("The dashed lines cut each beaker into equal parts. Shade ", False), ("1", True),
                                 (" part.", False)], 12)
        y -= 20
    y = rule(c, y)
    y = q(c, y, "2.", ["Juanita cut her string cheese into equal pieces. Name the fraction",
                       "of the string cheese that is shaded."])
    if S():
        y = word_bank(c, MARGIN + 26, y, ["1 third", "1 fourth", "1 sixth"])
    for n in (3, 6, 4):
        strip(c, MARGIN + 30, y - 4, 220, 34, n, shaded=(0,))
        fr(c, MARGIN + 290, y - 26, f"{n} equal parts → 1 ___" if S() else "___", bw=90)
        y -= 64
    bottom(c, 1, 5)


def p6(c):
    y = top(c, "Lesson 1 Problem Set")
    y = q(c, y, "3.", ["Draw a small rectangle. Estimate to split it into equal parts."])
    for lab, n, name in (("a.", 2, "halves"), ("b.", 3, "thirds"), ("c.", 4, "fourths")):
        rich_line(c, MARGIN + 10, y - 20, [(lab, True)], 13)
        if S():
            rect_guides(c, MARGIN + 34, y - 4, 110, 40, cols=n)
            fr(c, MARGIN + 170, y - 24, f"{n - 1} line{'s' if n > 2 else ''} → {n} equal parts called ___", bw=80)
        else:
            draw_box(c, MARGIN + 34, y - 4, 110, 44)
            fr(c, MARGIN + 170, y - 24, f"Lines drawn: ___    {n} equal parts are called ___", bw=70)
        y -= 56
    y = rule(c, y)
    y = q(c, y, "4.", ["Each rectangle is 1 sheet of paper."])
    y = q(c, y, "a.", ["Estimate to show how you would cut the paper into the units below."])
    for k, (n, name) in enumerate(((7, "sevenths"), (9, "ninths"))):
        x = MARGIN + 60 + k * 220
        if S():
            rect_guides(c, x, y - 2, 140, 70, cols=n)
        else:
            c.setLineWidth(1.5)
            c.rect(x, y - 72, 140, 70)
            c.setLineWidth(1)
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(x + 70, y - 88, name)
    y -= 108
    y = q(c, y, "b.", ["What do you notice? How many lines for a rectangle with *20* equal parts?"])
    frames(c, MARGIN + 30, y - 2, ["Sevenths: 6 lines.  Ninths: 8 lines.  20 parts: ___ lines"] if S() else
           ["Sevenths: ___ lines   Ninths: ___ lines", "Lines = parts − ___      20 parts → ___ lines"])
    y -= 64
    y = rule(c, y)
    y = q(c, y, "5.", ["Rochelle has a *12*-inch strip of wood. She cuts it into *6*-inch pieces.",
                       "What fraction of the wood is one piece? Draw it."])
    strip(c, MARGIN + 40, y - 4, 288, 26, 2, labels=None, guides=not S())
    c.setFont("Sans", 10)
    for k in range(13):
        xx = MARGIN + 40 + k * 24
        c.line(xx, y - 30, xx, y - 36)
        if k % 6 == 0:
            c.drawCentredString(xx, y - 46, str(k))
    fr(c, MARGIN + 40, y - 74, "2 pieces → 1 ___" if S() else "12 ÷ 6 = ___ pieces → 1 ___", bw=60)
    bottom(c, 1, 6)


def p7_mod(c):
    y = top(c, "Lesson 1 Exit Ticket")
    y = q(c, y, "1.", ["Name the fraction that is shaded."])
    x_square(c, MARGIN + 60, y - 6, 90, shaded=(2,))
    fr(c, MARGIN + 40, y - 118, "___", bw=110)
    q(c, y + 21, "", [])
    rich_line(c, MARGIN + 290, y + 0, [("2.", True), ("  Estimate to partition the rectangle", False)], 13.5)
    rich_line(c, MARGIN + 312, y - 18, [("into thirds.", False)], 13.5)
    c.setLineWidth(1.5)
    c.rect(MARGIN + 320, y - 120, 150, 80)
    c.setLineWidth(1)
    y -= 160
    y = rule(c, y)
    y = q(c, y, "2.", ["A plumber has *12* feet of pipe. He cuts it into pieces that are each *3* feet long.",
                       "What fraction of the pipe would one piece represent?"])
    strip(c, MARGIN + 40, y - 6, 288, 26, 4, guides=True)
    c.setFont("Sans", 10)
    for k in range(13):
        xx = MARGIN + 40 + k * 24
        c.line(xx, y - 32, xx, y - 38)
        if k % 3 == 0:
            c.drawCentredString(xx, y - 48, str(k))
    frames(c, MARGIN + 30, y - 80, ["12 ÷ 3 = ___ pieces", "One piece is 1 ___ of the pipe."], bw=70)
    bottom(c, 1, 7)


def p7_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Name the fraction that is shaded."])
        x_square(c, MARGIN + 60, y - 6, 90, shaded=(2,))
        frames(c, MARGIN + 200, y - 30, ["4 equal parts", "1 is shaded", "1 ___"], bw=80)
        return y - 110
    exit_simplified(c, 1, 7, lesson)


# ================================================================== LESSON 2

def p9(c):
    y = top(c, "Lesson 2 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Anu needs to cut a piece of paper into *6* equal parts. Draw at least *3* pictures",
                     "to show how Anu can cut her paper so that all the parts are equal."])
    for k, (cols, rows) in enumerate(((6, 1), (3, 2), (2, 3))):
        x = MARGIN + 20 + k * 175
        if S():
            rect_guides(c, x, y - 10, 150, 100, cols=cols, rows=rows)
            c.setFont("Sans", 11)
            c.drawCentredString(x + 75, y - 128, f"{rows} row{'s' if rows > 1 else ''} of {cols}")
        else:
            c.setLineWidth(1.5)
            c.rect(x, y - 110, 150, 100)
            c.setLineWidth(1)
    y -= 160
    frames(c, MARGIN + 20, y, ["Trace the lines. Count: ___ equal parts in each.", "Each part is 1 ___ ."] if S() else
           ["Each picture has ___ equal parts.", "Each part is called 1 ___ ."], bw=80)
    bottom(c, 2, 9)


FOLDS = [(5, None), (3, [0.49, 0.33, 0.18]), (3, [0.26, 0.32, 0.42]), (3, None)]
STRIPS2 = [("a.", 4, (0, 1)), ("b.", 6, (1, 2, 3, 4, 5)), ("c.", 7, (1, 3, 5)), ("d.", 7, ())]


def p11(c):
    y = top(c, "Lesson 2 Problem Set")
    y = q(c, y, "1.", ["Circle the strips that are folded to make *equal* parts."])
    for k, (n, ws) in enumerate(FOLDS):
        x = MARGIN + 30 + (k % 2) * 250
        yy = y - 6 - (k // 2) * (62 if S() else 52)
        strip(c, x, yy, 190, 34, n, widths=ws, dash_lines=True)
        if S():
            c.setFont("Sans", 10)
            c.drawCentredString(x + 95, yy - 46, "equal?  yes / no")
    y -= 140 if S() else 120
    y = rule(c, y)
    y = q(c, y, "2.", ["Count the equal parts. Count the shaded parts."])
    for lab, n, sh in STRIPS2:
        rich_line(c, MARGIN + 10, y - 20, [(lab, True)], 13)
        strip(c, MARGIN + 34, y - 4, 230, 30, n, shaded=sh)
        if S():
            frames(c, MARGIN + 290, y - 12, [f"___ equal parts in all.", "___ are shaded."], gap=22, size=14)
        else:
            fr(c, MARGIN + 34, y - 54, "There are ___ equal parts in all.  ___ are shaded.", size=13)
        y -= 82
    bottom(c, 2, 11)


def p12(c):
    y = top(c, "Lesson 2 Problem Set")
    y = q(c, y, "", ["Use your fraction strips as tools to help you solve the following problems."], size=12.5)
    y = q(c, y, "3.", ["Noah, Pedro, and Sharon share a whole candy bar fairly. Which strip shows",
                       "how they each get an equal part? Draw the candy bar. Label Sharon's part."])
    if S():
        strip(c, MARGIN + 40, y - 4, 270, 40, 3, guides=True)
        for k, nm in enumerate(("Noah", "Pedro", "Sharon")):
            c.setFont("Sans", 11)
            c.drawCentredString(MARGIN + 40 + 45 + k * 90, y - 58, nm)
        fr(c, MARGIN + 340, y - 26, "3 people → 1 ___", bw=70)
    else:
        draw_box(c, MARGIN + 30, y - 2, 300, 66, "candy bar")
        fr(c, MARGIN + 350, y - 30, "___ strip.  Sharon: 1 ___", bw=60)
    y -= 100
    y = rule(c, y)
    y = q(c, y, "4.", ["Zeno bends a cardboard rectangle in *half*. Then he bends each half in half again."])
    y = q(c, y, "a.", ["What fraction of the cardboard is each part? Draw and label the matching strip."])
    if S():
        strip(c, MARGIN + 40, y - 4, 270, 40, 4, guides=True)
        fr(c, MARGIN + 340, y - 26, "2 × 2 = 4 parts → 1 ___", bw=70)
    else:
        draw_box(c, MARGIN + 30, y - 2, 300, 60)
        fr(c, MARGIN + 350, y - 30, "Each part: 1 ___", bw=70)
    y -= 92
    y = q(c, y, "b.", ["Zeno bends another cardboard in *thirds*. Then he bends each third in half again.",
                       "Which strip matches? Draw and label it."])
    if S():
        strip(c, MARGIN + 40, y - 4, 270, 40, 6, guides=True)
        fr(c, MARGIN + 340, y - 26, "3 × 2 = 6 parts → 1 ___", bw=70)
    else:
        draw_box(c, MARGIN + 30, y - 2, 300, 60)
        fr(c, MARGIN + 350, y - 30, "Each part: 1 ___", bw=70)
    bottom(c, 2, 12)


def thirds_models(c, x, y, simp):
    """The three models: unequal, correct (middle shaded), unequal."""
    strip(c, x, y, 120, 44, 3, shaded=(0,), widths=[0.4, 0.4, 0.2])
    strip(c, x + 165, y, 80, 44, 3, shaded=(1,))
    strip(c, x + 290, y, 110, 44, 3, shaded=(2,), widths=[0.25, 0.5, 0.25])
    if simp:
        c.setFont("Sans", 10)
        for k, xx in enumerate((x + 60, x + 205, x + 345)):
            c.drawCentredString(xx, y - 58, "equal?  yes / no")


def p13_mod(c):
    y = top(c, "Lesson 2 Exit Ticket")
    y = q(c, y, "1.", ["Circle the model that correctly shows *1 third* shaded."])
    thirds_models(c, MARGIN + 40, y - 6, False)
    y -= 80
    y = q(c, y, "2.", ["Count the equal parts and the shaded parts."])
    rgrid(c, MARGIN + 40, y - 4, 5, 2, 30, shaded=(1, 2, 3, 5, 7, 8, 9))
    fr(c, MARGIN + 240, y - 34, "There are ___ equal parts in all.  ___ are shaded.", size=13)
    y -= 100
    y = rule(c, y)
    y = q(c, y, "3.", ["Michael shares a piece of garlic bread equally with his *3* sisters.",
                       "Show how Michael and his 3 sisters can each get an equal share."])
    draw_box(c, MARGIN + 30, y - 4, 260, 110, "garlic bread")
    frames(c, MARGIN + 320, y - 40, ["1 + 3 = ___ people", "Each gets 1 ___"], bw=60)
    bottom(c, 2, 13)


def p13_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Circle the model that shows *1 third* shaded.", "All 3 parts must be equal."])
        thirds_models(c, MARGIN + 40, y - 6, True)
        return y - 80
    exit_simplified(c, 2, 13, lesson)


# ================================================================== LESSON 3

def jar(c, x, y, w, h, n, simp):
    c.setLineWidth(1.8)
    c.roundRect(x, y - h, w, h, 10)
    c.rect(x + w * 0.2, y, w * 0.6, 12)
    c.setLineWidth(1)
    if simp:
        c.setStrokeColor(GUIDE)
        c.setDash(3, 3)
        for k in range(1, n):
            c.line(x + 3, y - k * h / n, x + w - 3, y - k * h / n)
        c.setDash()
        c.setStrokeColor(black)


def p15(c):
    y = top(c, "Lesson 3 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Marcos has a *1*-liter jar of milk to share with his mother, father, and sister.",
                     "Draw a picture to show how he shares it so everyone gets the same amount.",
                     "What fraction of the milk does each person get?"])
    jar(c, MARGIN + 60, y - 20, 110, 180, 4, S())
    if S():
        for k, nm in enumerate(("Marcos", "mother", "father", "sister")):
            c.setFont("Sans", 11)
            c.drawString(MARGIN + 180, y - 20 - 22 - k * 45, nm)
    frames(c, MARGIN + 280, y - 60, ["1 + 3 = 4 people", "4 equal parts", "Each gets 1 ___ liter."] if S() else
           ["Marcos + ___ = ___ people", "The jar is cut into ___ equal parts.", "Each gets 1 ___ of a liter."], bw=60)
    bottom(c, 3, 15)


def para4(c, x, y, s, shaded):
    """Parallelogram made of 4 triangles (2 shaded), like the book's first shape."""
    B = [(x + k * s, y - s) for k in range(3)]
    T = [(x + s / 2 + k * s, y) for k in range(3)]
    tris = [(B[0], B[1], T[0]), (T[0], B[1], T[1]), (B[1], B[2], T[1]), (T[1], B[2], T[2])]
    for k, t in enumerate(tris):
        _poly(c, t, SHADE if k in shaded else white, lw=1.3)


def p17(c):
    y = top(c, "Lesson 3 Problem Set")
    y = q(c, y, "1.", ["Each shape is a whole divided into equal parts. Name the fractional unit,",
                       "then count and tell how many units are shaded. The first one is done for you."])
    yy = y - 8
    para4(c, MARGIN + 10, yy, 50, (0, 1))
    rgrid(c, MARGIN + 150, yy, 4, 2, 28, shaded=(0, 1, 2, 4, 6))
    rgrid(c, MARGIN + 290, yy, 1, 3, 19, cw=100, shaded=(0, 1, 2))
    circle(c, MARGIN + 470, yy - 30, 30, 2, shaded=(0,), start=60)
    yy -= 80
    labs = [("Fourths", "2 fourths are shaded."), ("eighths" if S() else "", ""), ("thirds" if S() else "", ""),
            ("halves" if S() else "", "")]
    for k, (u, s) in enumerate(labs):
        x = MARGIN + 5 + k * 135
        c.setFont("Sans", 12)
        c.drawString(x, yy, u if u else "")
        c.line(x, yy - 4, x + 120, yy - 4)
        c.drawString(x, yy - 22, s if k == 0 else ("___ are shaded." if S() else ""))
        if k:
            c.line(x, yy - 26, x + 120, yy - 26)
    y = yy - 48
    y = rule(c, y)
    y = q(c, y, "2.", ["Circle the shapes that are divided into *equal* parts.",
                       "Write a sentence telling what *equal parts* means."])
    yy = y - 6
    _poly(c, [(MARGIN + 20, yy - 70), (MARGIN + 80, yy - 70), (MARGIN + 50, yy)], white, lw=1.5)
    c.setDash(3, 3)
    c.line(MARGIN + 50, yy, MARGIN + 50, yy - 70)
    c.line(MARGIN + 120, yy - 35, MARGIN + 210, yy - 35)
    c.line(MARGIN + 150, yy, MARGIN + 150, yy - 70)
    c.setDash()
    _poly(c, [(MARGIN + 110, yy), (MARGIN + 205, yy), (MARGIN + 215, yy - 12), (MARGIN + 215, yy - 70),
              (MARGIN + 110, yy - 70)], None, lw=1.5)
    strip(c, MARGIN + 240, yy, 66, 70, 3, dash_lines=True)
    _poly(c, [(MARGIN + 330, yy - 35), (MARGIN + 375, yy), (MARGIN + 420, yy - 35), (MARGIN + 375, yy - 70)], None)
    c.setDash(3, 3)
    for f in (0.2, 0.45, 0.75):
        hw = 45 * (1 - abs(1 - 2 * f))
        c.line(MARGIN + 375 - hw, yy - 70 * f, MARGIN + 375 + hw, yy - 70 * f)
    c.setDash()
    circle(c, MARGIN + 475, yy - 35, 35, 8, guides=False)
    if S():
        c.setFont("Sans", 10)
        for xx in (MARGIN + 50, MARGIN + 162, MARGIN + 273, MARGIN + 375, MARGIN + 475):
            c.drawCentredString(xx, yy - 88, "yes / no")
    y = yy - 108
    fr(c, MARGIN + 10, y, "Equal parts are the same ___ ." if S() else "Equal parts means ___", bw=110)
    y -= 30
    y = rule(c, y)
    y = q(c, y, "3.", ["Each shape is 1 whole. Estimate to divide each into *4* equal parts."])
    yy = y - 6
    if S():
        rect_guides(c, MARGIN + 30, yy, 120, 60, cols=4)
    else:
        c.setLineWidth(1.5)
        c.rect(MARGIN + 30, yy - 60, 120, 60)
        c.setLineWidth(1)
    c.setLineWidth(1.5)
    c.line(MARGIN + 190, yy - 30, MARGIN + 330, yy - 30)
    c.setLineWidth(1)
    c.circle(MARGIN + 190, yy - 30, 3, fill=1)
    c.circle(MARGIN + 330, yy - 30, 3, fill=1)
    circle(c, MARGIN + 430, yy - 30, 34, 4 if S() else 1, guides=True)
    fr(c, MARGIN + 30, yy - 86, "Fractional unit: ___", bw=110)
    bottom(c, 3, 17)


def p18(c):
    y = top(c, "Lesson 3 Problem Set")
    y = q(c, y, "4.", ["Each shape is 1 whole. Divide and shade to show the given fraction."])
    yy = y - 20
    for k, lab in enumerate(("1 half", "1 sixth", "1 third")):
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(MARGIN + 70 + k * 190, yy + 6, lab)
    _poly(c, [(MARGIN + 25, yy - 80), (MARGIN + 115, yy - 80), (MARGIN + 100, yy), (MARGIN + 40, yy)], None)
    if S():
        c.setStrokeColor(GUIDE)
        c.setDash(3, 3)
        c.line(MARGIN + 70, yy, MARGIN + 70, yy - 80)
        c.setDash()
        c.setStrokeColor(black)
    strip(c, MARGIN + 190, yy - 30, 150, 20, 6, guides=True) if S() else strip(c, MARGIN + 190, yy - 30, 150, 20, 1)
    circle(c, MARGIN + 450, yy - 40, 42, 3, guides=True) if S() else circle(c, MARGIN + 450, yy - 40, 42, 1)
    y = yy - 110
    y = rule(c, y)
    y = q(c, y, "5.", ["Each shape is 1 whole. Divide each into equal parts (do *not* draw fourths).",
                       "Use a *different* unit for each. Write the unit's name below the shape."])
    yy = y - 6
    if S():
        rect_guides(c, MARGIN + 20, yy, 130, 60, cols=2)
    else:
        c.setLineWidth(1.5)
        c.rect(MARGIN + 20, yy - 60, 130, 60)
        c.setLineWidth(1)
    c.setLineWidth(1.5)
    c.line(MARGIN + 200, yy - 30, MARGIN + 340, yy - 30)
    c.setLineWidth(1)
    if S():
        for k in range(1, 3):
            c.line(MARGIN + 200 + k * 140 / 3, yy - 24, MARGIN + 200 + k * 140 / 3, yy - 36)
    c.circle(MARGIN + 200, yy - 30, 3, fill=1)
    c.circle(MARGIN + 340, yy - 30, 3, fill=1)
    circle(c, MARGIN + 440, yy - 30, 34, 6 if S() else 1, guides=True)
    yy -= 84
    for k, w in enumerate(("halves" if S() else "", "thirds" if S() else "", "sixths" if S() else "")):
        x = MARGIN + 20 + k * 180
        c.line(x, yy, x + 140, yy)
        c.setFont("Sans", 11)
        c.drawString(x, yy + 4, w)
    y = yy - 30
    y = rule(c, y)
    y = q(c, y, "6.", ["Charlotte wants to equally share a candy bar with *4* friends. Draw the candy bar.",
                       "Show how she divides it. What fraction does each person receive?"])
    if S():
        strip(c, MARGIN + 40, y - 6, 300, 44, 5, guides=True)
        fr(c, MARGIN + 40, y - 80, "1 + 4 = ___ people.  Each person receives 1 ___ .", bw=60)
    else:
        draw_box(c, MARGIN + 30, y - 4, 330, 70)
        fr(c, MARGIN + 30, y - 100, "___ people.  Each person receives ___ .", bw=90)
    bottom(c, 3, 18)


def p19_mod(c):
    y = top(c, "Lesson 3 Exit Ticket")
    y = q(c, y, "1.", ["Name the shaded part."])
    strip(c, MARGIN + 30, y - 4, 210, 34, 7, shaded=(1, 2, 5, 6))
    fr(c, MARGIN + 270, y - 24, "___ sevenths are shaded.", bw=60)
    y -= 70
    y = rule(c, y)
    y = q(c, y, "2.", ["Circle the shapes that are divided into equal parts."])
    yy = y - 50
    cx = MARGIN + 100
    pts = [(cx + 40 * math.cos(math.radians(90 + 72 * k)), yy + 40 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    _poly(c, pts, None)
    c.setDash(3, 3)
    c.line(cx, yy + 40, cx, yy - 32)
    c.setDash()
    c.setLineWidth(1.5)
    c.circle(MARGIN + 250, yy, 40)
    c.setLineWidth(1)
    c.setDash(3, 3)
    c.line(MARGIN + 262, yy + 38, MARGIN + 232, yy - 34)
    c.setDash()
    hexagon(c, MARGIN + 400, yy, 42, "tri6", guides=True)
    y = yy - 70
    y = rule(c, y)
    y = q(c, y, "3.", ["Steven wants to equally share his pizza with his *3* sisters.",
                       "What fraction of the pizza do he and each sister receive?"])
    draw_box(c, MARGIN + 30, y - 4, 200, 120, "pizza")
    fr(c, MARGIN + 260, y - 60, "He and each sister receive ___ .", bw=90)
    bottom(c, 3, 19)


def p19_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Count the shaded parts."])
        strip(c, MARGIN + 30, y - 4, 210, 34, 7, shaded=(1, 2, 5, 6))
        frames(c, MARGIN + 270, y - 6, ["7 equal parts", "___ sevenths are shaded."], gap=26, bw=50)
        return y - 70
    exit_simplified(c, 3, 19, lesson)


# ================================================================== LESSON 4

def p21(c):
    y = top(c, "Lesson 4 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Mr. Ramos sliced an orange into *8* equal pieces. He ate *1* slice. Draw the 8 slices.",
                     "Shade the slice he ate. What fraction did he eat? What fraction did he *not* eat?"])
    if S():
        circle(c, MARGIN + 120, y - 100, 80, 8, guides=True)
    else:
        draw_box(c, MARGIN + 30, y - 4, 200, 190, "orange")
    frames(c, MARGIN + 270, y - 60, ["8 slices.  Shade 1.", "He ate 1 ___ .", "He did not eat ___ eighths."] if S() else
           ["The orange has ___ equal slices.", "He ate ___ .", "He did not eat ___ ."], bw=70)
    bottom(c, 4, 21)


def unit_draw(c, y, num, name, n):
    y = q(c, y, num, [f"Draw a picture to show 1 whole partitioned into *{name}*.",
                      "Shade and label *1* fractional unit."])
    if S():
        strip(c, MARGIN + 40, y - 6, 300, 44, n, guides=True)
        fr(c, MARGIN + 370, y - 30, f"Label: 1 ___", bw=70)
        return y - 90
    draw_box(c, MARGIN + 30, y - 4, 330, 110)
    fr(c, MARGIN + 380, y - 60, "Label: 1 ___", bw=60)
    return y - 136


def p23(c):
    y = top(c, "Lesson 4 Problem Set")
    for num, name, n in (("1.", "halves", 2), ("2.", "thirds", 3), ("3.", "fourths", 4)):
        y = unit_draw(c, y, num, name, n)
        y = rule(c, y + 10)
    bottom(c, 4, 23)


def p24(c):
    y = top(c, "Lesson 4 Problem Set")
    for num, name, n in (("4.", "sixths", 6), ("5.", "eighths", 8)):
        y = unit_draw(c, y, num, name, n)
        y = rule(c, y + 10)
    y = q(c, y, "6.", ["Extension: Draw a picture to show how *3* (or *4*) groups used the yarn",
                       "to show different fractional units."])
    draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 120)
    bottom(c, 4, 24)


def para6(c, x, y, cell, shaded=(1,)):
    """Slanted 3 x 2 parallelogram of 6 equal parts."""
    sh = 0.35 * cell
    for j in range(2):
        for i in range(3):
            k = j * 3 + i
            off = (1 - j) * sh
            pts = [(x + i * cell + off, y - j * cell), (x + (i + 1) * cell + off, y - j * cell),
                   (x + (i + 1) * cell + off - sh, y - (j + 1) * cell), (x + i * cell + off - sh, y - (j + 1) * cell)]
            _poly(c, pts, SHADE if k in shaded else white, lw=1.3)


def p25_mod(c):
    y = top(c, "Lesson 4 Exit Ticket")
    y = q(c, y, "", ["Each shape is 1 whole. Estimate to equally partition the shape and shade the fraction."])
    rich_line(c, MARGIN, y - 30, [("1.", True), ("  1 fourth", False)], 14)
    c.setLineWidth(1.5)
    c.rect(MARGIN + 140, y - 90, 80, 80)
    c.setLineWidth(1)
    y -= 120
    rich_line(c, MARGIN, y, [("2.", True), ("  1 fifth", False)], 14)
    c.setLineWidth(1.5)
    c.line(MARGIN + 140, y + 4, MARGIN + 380, y + 4)
    c.setLineWidth(1)
    y -= 50
    y = rule(c, y)
    y = q(c, y, "3.", ["The shape is 1 whole. Write the fraction for the shaded part."])
    para6(c, MARGIN + 60, y - 6, 40)
    fr(c, MARGIN + 260, y - 40, "The shaded part is ___ .", bw=90)
    bottom(c, 4, 25)


def p25_simp(c):
    def lesson(c, y):
        y = q(c, y, "3.", ["The shape is 1 whole. Name the shaded part."])
        para6(c, MARGIN + 60, y - 6, 34)
        frames(c, MARGIN + 240, y - 10, ["___ equal parts", "1 is shaded", "The shaded part is 1 ___ ."], gap=26, bw=60)
        return y - 90
    exit_simplified(c, 4, 25, lesson)


# ================================================================== LESSON 5

def p27(c):
    y = top(c, "Lesson 5 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Tugu made *2* pizzas for himself and his *5* friends to share. He wants everyone",
                     "to have an equal share. Should he cut the pizzas into halves, thirds, or fourths?"])
    if S():
        circle(c, MARGIN + 100, y - 80, 60, 3, guides=True)
        circle(c, MARGIN + 250, y - 80, 60, 3, guides=True)
        frames(c, MARGIN + 340, y - 30, ["1 + 5 = 6 people", "2 pizzas × 3 = ___", "Cut into ___ ."], bw=60)
    else:
        draw_box(c, MARGIN + 30, y - 4, 280, 150)
        frames(c, MARGIN + 330, y - 30, ["___ people", "Halves: 2 × 2 = ___ pieces", "Thirds: 2 × 3 = ___ pieces",
                                         "Fourths: 2 × 4 = ___ pieces", "He should cut ___ ."], bw=40, size=13)
    bottom(c, 5, 27)


def two_ways(c, x, y, n, w=110, h=60, simp=False, done=False):
    """Two rectangles: first already cut one way (Simplified) and the second to cut another way."""
    if simp:
        rect_guides(c, x, y, w, h, cols=n)
        rect_guides(c, x + w + 50, y, w, h, rows=n)
    else:
        for k in range(2):
            c.setLineWidth(1.5)
            c.rect(x + k * (w + 50), y - h, w, h)
            c.setLineWidth(1)


def p29(c):
    y = top(c, "Lesson 5 Problem Set")
    y = q(c, y, "1.", ["Partition the rectangles in *2* different ways to show equal shares."])
    for lab, n in (("a.  2 halves", 2), ("b.  3 thirds", 3), ("c.  4 fourths", 4)):
        rich_line(c, MARGIN + 10, y - 4, [(lab, True)], 13)
        two_ways(c, MARGIN + 120, y - 16, n, simp=S())
        y -= 92
    if S():
        rich_line(c, MARGIN, y + 2, [("Trace the dashed lines. One cuts up and down; one cuts across.", False)], 12)
        y -= 18
    y = rule(c, y)
    y = q(c, y, "2.", ["Build the original whole square using the rectangle half and the half",
                       "made from your *4* small triangles. Draw it below."])
    s = 130
    x = MARGIN + 60
    if S():
        c.setFillColor(SHADE)
        c.rect(x, y - 10 - s, s / 2, s, fill=1)
        c.setFillColor(black)
        c.setStrokeColor(GUIDE)
        c.setDash(3, 3)
        c.line(x + s / 2, y - 10, x + s, y - 10 - s)
        c.line(x + s, y - 10, x + s / 2, y - 10 - s)
        c.setDash()
        c.setStrokeColor(black)
        c.setLineWidth(1.5)
        c.rect(x, y - 10 - s, s, s)
        c.setLineWidth(1)
        frames(c, x + s + 40, y - 40, ["Left half: 1 rectangle", "Right half: ___ triangles", "2 halves = 1 ___"], bw=60)
    else:
        draw_box(c, x - 30, y - 4, 260, 150)
    bottom(c, 5, 29)


def checklist(c, x, y, steps, size=13):
    for s in steps:
        c.rect(x, y - 2, 11, 11)
        rich_line(c, x + 20, y, parts(s), size)
        y -= 22
    return y


def p30(c):
    y = top(c, "Lesson 5 Problem Set")
    y = q(c, y, "3.", ["Use different-colored halves of a whole square. Check each step."])
    y = checklist(c, MARGIN + 26, y, ["a. Cut the square in half to make *2* equal rectangles.",
                                      "b. Rearrange the halves to make a new rectangle (no gaps or overlaps).",
                                      "c. Cut each part in half to make *4* equal squares.",
                                      "d. Rearrange the shares to make different polygons.",
                                      "e. Draw one of your new polygons below."])
    draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 120)
    if S():
        for k in range(4):
            c.setFillColor(SHADE if k % 2 == 0 else LIGHT)
            c.rect(MARGIN + 300 + k * 34, y - 90, 30, 30, fill=1)
        c.setFillColor(black)
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 300, y - 106, "4 equal squares (fourths)")
    y -= 150
    y = rule(c, y)
    y = q(c, y, "4.", ["Extension: Cut out the circle. Check each step."])
    y = checklist(c, MARGIN + 26, y, ["a. Cut the circle in half.", "b. Rearrange the halves into a new shape.",
                                      "c. Cut each equal share in half.", "d. Rearrange the shares into a new shape.",
                                      "e. Draw your new shape below."])
    draw_box(c, MARGIN + 26, y - 4, W - 2 * MARGIN - 26, 110)
    bottom(c, 5, 30)


def p31_mod(c):
    y = top(c, "Lesson 5 Exit Ticket")
    y = q(c, y, "", ["Partition the rectangles in *2* different ways to show equal shares."])
    for lab, n in (("1.  2 halves", 2), ("2.  3 thirds", 3), ("3.  4 fourths", 4)):
        rich_line(c, MARGIN + 10, y - 4, [(lab, True)], 13)
        two_ways(c, MARGIN + 140, y - 20, n, w=90, h=80)
        y -= 120
    bottom(c, 5, 31)


def p31_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Show *2 halves* two different ways. Trace the dashed lines."])
        rect_guides(c, MARGIN + 40, y - 6, 110, 70, cols=2)
        c.setStrokeColor(GUIDE)
        c.setDash(3, 3)
        c.line(MARGIN + 210, y - 6, MARGIN + 320, y - 76)
        c.setDash()
        c.setStrokeColor(black)
        c.setLineWidth(1.5)
        c.rect(MARGIN + 210, y - 76, 110, 70)
        c.setLineWidth(1)
        fr(c, MARGIN + 350, y - 44, "2 equal ___", bw=70)
        return y - 96
    exit_simplified(c, 5, 31, lesson)


# ================================================================== LESSON 6

def p35(c):
    y = top(c, "Lesson 6 Application Problem")
    y = q(c, y, "", ["Draw a sketch of the hexagon partitioned into *thirds*. You can trace the pattern block."])
    hexagon(c, MARGIN + 140, y - 110, 90, "rh3" if S() else "whole", guides=S())
    if S():
        fr(c, MARGIN + 300, y - 110, "3 equal parts → 1 ___", bw=70)
    y -= 240
    y = rule(c, y)
    y = q(c, y, "", ["Draw a sketch of the hexagon partitioned into *sixths*. You can trace the pattern block."])
    hexagon(c, MARGIN + 140, y - 110, 90, "tri6" if S() else "whole", guides=S())
    if S():
        fr(c, MARGIN + 300, y - 110, "6 equal parts → 1 ___", bw=70)
    bottom(c, 6, 35)


def p37(c):
    y = top(c, "Lesson 6 Problem Set")
    y = q(c, y, "1.", ["Write the number shown by the *second* picture in each."])
    y = q(c, y, "a.", ["This rectangle represents 1 whole."])
    strip(c, MARGIN + 40, y - 2, 300, 40, 6)
    if S():
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 350, y - 26, "6 parts = 1 whole")
    y -= 56
    strip(c, MARGIN + 40, y - 2, 250, 40, 5, widths=[0.2] * 5)
    eq(c, MARGIN + 320, y - 28, ["= ", ("5" if S() else "", "6" if S() else "")] if S() else ["= ", ("", "")])
    y -= 60
    y = q(c, y, "b.", ["This circle represents 1 whole."])
    circle(c, MARGIN + 70, y - 26, 24, 4)
    if S():
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 104, y - 30, "4 parts = 1 whole")
    y -= 66
    c.setLineWidth(1.5)
    cx, cy, r = MARGIN + 70, y - 26, 24
    p = c.beginPath()
    p.moveTo(cx, cy)
    p.arcTo(cx - r, cy - r, cx + r, cy + r, 90, 270)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.line(cx, cy, cx - r, cy)
    c.setLineWidth(1)
    eq(c, MARGIN + 120, y - 30, ["= ", ("", "4" if S() else "")])
    y -= 70
    y = q(c, y, "c.", ["This hexagon represents 1 whole."])
    hexagon(c, MARGIN + 75, y - 34, 32, "rh3", shaded=(0, 1, 2))
    if S():
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 120, y - 38, "3 parts = 1 whole")
    y -= 82
    rich_line(c, MARGIN + 26, y, [("What number is represented by the shaded part?", False)], 13)
    hexagon(c, MARGIN + 400, y + 4, 32, "rh3", shaded=(1, 2))
    eq(c, MARGIN + 450, y, ["= ", ("", "3" if S() else "")])
    bottom(c, 6, 37)


def p38(c):
    y = top(c, "Lesson 6 Problem Set")
    y = q(c, y, "2.", ["The square represents 1 whole."])
    c.setLineWidth(1.5)
    c.rect(MARGIN + 40, y - 60, 56, 56)
    c.setLineWidth(1)
    rich_line(c, MARGIN + 120, y - 34, [("Draw a representation of the number", False)], 13)
    sfrac(c, MARGIN + 380, y - 30, 1, 2, size=14)
    if S():
        rect_guides(c, MARGIN + 420, y - 4, 56, 56, cols=2)
    y -= 90
    y = rule(c, y)
    y = q(c, y, "3.", ["a. Draw a picture to represent *3 fourths*."])
    if S():
        strip(c, MARGIN + 40, y - 4, 240, 40, 4, guides=True)
        rich_line(c, MARGIN + 300, y - 28, [("Shade 3 parts.", False)], 12)
    else:
        draw_box(c, MARGIN + 30, y - 2, 300, 70)
    y -= 90
    eq(c, MARGIN + 26, y, ["b. Write the fraction form for 3 fourths:  ", ("3" if S() else "", "")], size=14)
    y -= 50
    y = rule(c, y)
    y = q(c, y, "4.", ["a. Sarah ate *2 thirds* of a candy bar. Draw a picture of the part she ate."])
    if S():
        strip(c, MARGIN + 40, y - 4, 240, 40, 3, guides=True)
        rich_line(c, MARGIN + 300, y - 28, [("Shade 2 parts.", False)], 12)
    else:
        draw_box(c, MARGIN + 30, y - 2, 300, 70)
    y -= 90
    eq(c, MARGIN + 26, y, ["b. The number for how much Sarah ate:  ", ("", "3" if S() else "")], size=14)
    bottom(c, 6, 38)


NL = [("a.", 3, {1: None, 2: "2/3"}, {1: "1/3"}), ("b.", 4, {1: "1/4", 2: None, 3: None}, {2: "2/4"}),
      ("c.", 8, {1: None, 2: None, 3: None, 4: None, 5: None, 6: "6/8", 7: None}, {1: "1/8", 2: "2/8"}),
      ("d.", 2, {1: None}, {})]


def p39(c):
    y = top(c, "Lesson 6 Problem Set")
    y = q(c, y, "5.", ["Fill in the missing numbers on the number lines."])
    if S():
        rich_line(c, MARGIN + 26, y, [("Count the jumps from 0. The bottom number = parts between 0 and 1.", False)], 12)
        y -= 22
    for lab, n, labels, hints in NL:
        rich_line(c, MARGIN, y - 20, [(lab, True)], 13)
        lb = dict(labels)
        if S():
            for k, v in hints.items():
                lb[k] = v
            for k in range(n):
                c.setStrokeColor(GUIDE)
                c.arc(MARGIN + 50 + k * 400 / n, y - 26, MARGIN + 50 + (k + 1) * 400 / n, y - 2, 0, 180)
                c.setStrokeColor(black)
        numline(c, MARGIN + 50, y - 20, 400, n, lb)
        y -= 120
    bottom(c, 6, 39)


def p41_mod(c):
    y = top(c, "Lesson 6 Exit Ticket")
    y = q(c, y, "1.", ["a. Draw a picture to represent *2 thirds*."])
    draw_box(c, MARGIN + 30, y - 2, 300, 90)
    y -= 110
    eq(c, MARGIN + 26, y, ["b. Write the fraction form for 2 thirds:  ", ("", "")], size=14)
    y -= 50
    y = rule(c, y)
    y = q(c, y, "2.", ["Fill in the missing numbers on the number line."])
    numline(c, MARGIN + 60, y - 30, 360, 6, {1: None, 2: None, 3: "3/6", 4: None, 5: "5/6"})
    bottom(c, 6, 41)


def p41_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Fill in the missing numbers. Count by sixths."])
        numline(c, MARGIN + 60, y - 20, 360, 6, {1: "1/6", 2: None, 3: "3/6", 4: None, 5: "5/6"})
        return y - 80
    exit_simplified(c, 6, 41, lesson)


# ================================================================== LESSON 7

def p47(c):
    y = top(c, "Lesson 7 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Ms. Browne cut a *6*-meter rope into *3* equal pieces to make jump ropes.",
                     "Mr. Ware cut a *5*-meter rope into *3* equal pieces.",
                     "Which class has longer jump ropes?"])
    for k, (name, m) in enumerate((("Ms. Browne", 6), ("Mr. Ware", 5))):
        yy = y - 10 - k * 70
        rich_line(c, MARGIN, yy - 18, [(name, True)], 12)
        strip(c, MARGIN + 90, yy, m * 50, 26, 3, guides=not S(), labels=None)
        c.setFont("Sans", 10)
        for t in range(m + 1):
            c.line(MARGIN + 90 + t * 50, yy - 26, MARGIN + 90 + t * 50, yy - 32)
            c.drawCentredString(MARGIN + 90 + t * 50, yy - 42, str(t))
    y -= 160
    frames(c, MARGIN + 20, y, ["Same 3 pieces.  Longer rope → longer pieces.", "___ class has longer jump ropes."] if S()
           else ["6 m ÷ 3 = ___ m each      5 m ÷ 3 = less than ___ m", "___ class has longer jump ropes."], bw=90)
    y -= 80
    y = q(c, y, "", ["*Extension:* How long are the jump ropes in Ms. Browne's class?"])
    fr(c, MARGIN + 20, y - 6, "6 ÷ 3 = ___ meters", bw=50)
    bottom(c, 7, 47)


def tri2(c, x, y, s):
    _poly(c, [(x, y - s), (x + s, y - s), (x + s / 2, y)], white, lw=1.4)
    _poly(c, [(x, y - s), (x + s / 2, y - s), (x + s / 2, y)], SHADE, lw=1.2)


def strip_slant(c, x, y, n, shade, ang=-35, L=120, h=12):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    for k in range(n):
        p0 = (x + dx * L * k / n, y + dy * L * k / n)
        p1 = (x + dx * L * (k + 1) / n, y + dy * L * (k + 1) / n)
        pts = [p0, p1, (p1[0] + nx * h, p1[1] + ny * h), (p0[0] + nx * h, p0[1] + ny * h)]
        _poly(c, pts, SHADE if k == shade else white, lw=1.2)


def tri6_rect(c, x, y, w, h, shade_k=3):
    rh = h / 3
    k = 0
    for j in range(3):
        top_, bot = y - j * rh, y - (j + 1) * rh
        for t in ((x, bot), (x + w, top_)):
            pass
        t1 = [(x, top_), (x + w, top_), (x, bot)]
        t2 = [(x + w, top_), (x + w, bot), (x, bot)]
        _poly(c, t1, SHADE if k == shade_k else white, lw=1.2)
        k += 1
        _poly(c, t2, SHADE if k == shade_k else white, lw=1.2)
        k += 1


CHART7 = [("a.", "2", "1", "1 half", "1/2"), ("b.", "3", "1", "1 third", "1/3"), ("c.", "4", "1", "1 fourth", "1/4"),
          ("d.", "5", "1", "1 fifth", "1/5"), ("e.", "6", "1", "1 sixth", "1/6"), ("f.", "8", "1", "1 eighth", "1/8")]


def chart_heads(c, x, y, heads, cw, pic_w, h=34):
    c.setFillColor(LIGHT)
    c.rect(x, y - h, pic_w + sum(cw), h, fill=1)
    c.setFillColor(black)
    xx = x + pic_w
    for hd, w in zip(heads, cw):
        c.setFont("Sans-Bold", 10)
        lines = hd.split("|")
        for k, ln in enumerate(lines):
            c.drawCentredString(xx + w / 2, y - 14 - k * 11 + (len(lines) - 1) * 4, ln)
        xx += w
    return y - h


def chart_row(c, x, y, vals, cw, pic_w, rh, simp_given=0):
    """vals: 4 answers; simp_given: how many leading columns are pre-filled on the Simplified copy."""
    c.rect(x, y - rh, pic_w, rh)
    xx = x + pic_w
    for k, (v, w) in enumerate(zip(vals, cw)):
        c.rect(xx, y - rh, w, rh)
        if S() and k < simp_given:
            if "/" in v:
                a, b = v.split("/")
                sfrac(c, xx + w / 2, y - rh / 2, a, b, size=13)
            else:
                c.setFont("Sans-Bold", 14)
                c.drawCentredString(xx + w / 2, y - rh / 2 - 5, v)
        xx += w
    return y - rh


def p49(c):
    y = top(c, "Lesson 7 Problem Set")
    y = q(c, y, "1.", ["Fill in the chart. Each image is one whole."])
    cw, pic_w, rh = [86, 96, 90, 90], 140, 78
    x = MARGIN + 10
    y = chart_heads(c, x, y, ["Total Number|of Equal Parts", "Equal Parts|Shaded", "Unit Form", "Fraction Form"], cw, pic_w)
    for k, (lab, a, b, u, f) in enumerate(CHART7):
        chart_row(c, x, y, [a, b, u, f], cw, pic_w, rh, simp_given=2)
        c.setFont("Sans-Bold", 11)
        c.drawString(x + 4, y - 14, lab)
        cx, cy = x + 30, y - 10
        if lab == "a.":
            tri2(c, cx + 10, cy - 4, 56)
        elif lab == "b.":
            strip(c, cx, cy - 26, 96, 12, 3, shaded=(0,))
        elif lab == "c.":
            x_square(c, cx + 14, cy - 2, 58, shaded=(3,))
        elif lab == "d.":
            strip_slant(c, cx, cy - 6, 5, 2, L=100)
        elif lab == "e.":
            tri6_rect(c, cx + 10, cy - 2, 70, 60, shade_k=3)
        else:
            rgrid(c, cx + 4, cy - 6, 4, 2, 24, cw=24, shaded=(5,))
        y -= rh
    bottom(c, 7, 49)


def p50(c):
    y = top(c, "Lesson 7 Problem Set")
    y = q(c, y, "2.", ["Andre cut his first cake into *8* pieces for him and his 7 friends.",
                       "Did Andre cut the cake into eighths? Explain."])
    rgrid(c, MARGIN + 60, y - 4, 1, 2, 44, cw=1)
    xx = MARGIN + 60
    for w in (22, 42, 32, 42):
        for j in range(2):
            c.rect(xx, y - 4 - (j + 1) * 44, w, 44)
        xx += w
    c.setLineWidth(1.5)
    c.rect(MARGIN + 60, y - 92, 138, 88)
    c.setLineWidth(1)
    frames(c, MARGIN + 230, y - 30, ["Are the pieces equal?  yes / no", "Eighths?  yes / no"] if S() else
           ["Are all 8 pieces the same size? ___", "Eighths? ___  because ___"], bw=70)
    y -= 112
    y = rule(c, y)
    y = q(c, y, "3.", ["Two more friends came. Andre and his *9* friends share the second cake equally.",
                       "Show how to slice it. What fraction will each person get?"])
    if S():
        rect_guides(c, MARGIN + 60, y - 4, 200, 88, cols=5, rows=2)
        fr(c, MARGIN + 290, y - 44, "1 + 9 = 10 people → 1 ___", bw=60)
    else:
        c.setLineWidth(1.5)
        c.rect(MARGIN + 60, y - 92, 200, 88)
        c.setLineWidth(1)
        frames(c, MARGIN + 290, y - 30, ["___ people", "Each gets ___ of the cake."], bw=60)
    y -= 112
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Andre thinks ", ("1", "10"), " of the cake is less than ", ("1", "8"),
                           ". But 10 > 8!"], size=13)
    y = q(c, y - 26, "", ["Draw 2 identical rectangles. Shade 1 tenth of one and 1 eighth of the other.",
                          "Label the unit fractions. Explain which slice is bigger."])
    for k, n in enumerate((10, 8)):
        yy = y - 4 - k * 56
        if S():
            strip(c, MARGIN + 60, yy, 300, 36, n, shaded=(0,))
            sfrac(c, MARGIN + 40, yy - 18, 1, n, size=12)
        else:
            draw_box(c, MARGIN + 30, yy, 340, 44)
    eq(c, MARGIN + 26, y - 130, ["The ", ("1", "8"), " slice is bigger" if S() else " ___ slice is bigger",
                                 ". More parts → smaller parts." if S() else " because ___"], size=13)
    bottom(c, 7, 50)


def p51_mod(c):
    y = top(c, "Lesson 7 Exit Ticket")
    y = q(c, y, "1.", ["Fill in the chart."])
    cw, pic_w, rh = [86, 96, 90, 90], 140, 70
    x = MARGIN + 10
    y = chart_heads(c, x, y, ["Total Number|of Equal Parts", "Equal Parts|Shaded", "Unit Form", "Fraction Form"], cw, pic_w)
    chart_row(c, x, y, ["6", "1", "1 sixth", "1/6"], cw, pic_w, rh)
    rgrid(c, x + 34, y - 14, 3, 2, 22, cw=24, shaded=(1,))
    y -= rh + 30
    y = q(c, y, "2.", ["Each image is 1 whole. Write the fraction that is shaded."])
    rgrid(c, MARGIN + 30, y - 4, 1, 8, 11, cw=100, shaded=(3,))
    _poly(c, [(MARGIN + 200, y - 96), (MARGIN + 250, y - 96), (MARGIN + 270, y - 6), (MARGIN + 220, y - 6)], white)
    _poly(c, [(MARGIN + 220, y - 6), (MARGIN + 270, y - 6), (MARGIN + 250, y - 96)], SHADE, lw=1.2)
    strip_slant(c, MARGIN + 340, y - 60, 4, 1, ang=20, L=110, h=16)
    for xx in (MARGIN + 80, MARGIN + 235, MARGIN + 395):
        sfrac(c, xx, y - 122, "", "", size=14)
    y -= 160
    y = rule(c, y)
    y = q(c, y, "3.", ["Draw two identical rectangles. Partition one into *4* equal parts and the other",
                       "into *8* equal parts. Label the unit fractions and shade 1 part in each."])
    draw_box(c, MARGIN + 30, y - 4, 330, 110)
    eq(c, MARGIN + 26, y - 140, ["Explain why ", ("1", "4"), " is bigger than ", ("1", "8"), ":  ___"], size=13)
    bottom(c, 7, 51)


def p51_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Count the parts. Write the unit fraction."])
        rgrid(c, MARGIN + 40, y - 4, 3, 2, 30, cw=34, shaded=(1,))
        frames(c, MARGIN + 200, y - 10, ["6 equal parts", "1 is shaded"], gap=26, bw=40)
        eq(c, MARGIN + 200, y - 66, ["Fraction:  ", ("1", "")], size=15)
        return y - 90
    exit_simplified(c, 7, 51, lesson)


# ================================================================== LESSON 8

def p53(c):
    y = top(c, "Lesson 8 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Chloe's dad partitions his garden into *4* equal sections to plant tomatoes,",
                     "squash, peppers, and cucumbers. What fraction of the garden is for tomatoes?"])
    if S():
        rgrid(c, MARGIN + 40, y - 6, 4, 1, 60, cw=70, shaded=(0,))
        for k, v in enumerate(("tomatoes", "squash", "peppers", "cucumbers")):
            c.setFont("Sans", 10)
            c.drawCentredString(MARGIN + 75 + k * 70, y - 80, v)
        eq(c, MARGIN + 340, y - 40, ["Tomatoes:  ", ("1", "")], size=15)
    else:
        draw_box(c, MARGIN + 30, y - 4, 280, 100, "garden")
        eq(c, MARGIN + 340, y - 50, ["Tomatoes:  ", ("", "")], size=15)
    y -= 130
    y = q(c, y, "", ["*Extension:* He adds beans and lettuce, with equal sections for all.",
                     "What fraction do the tomatoes have now?"])
    if S():
        rgrid(c, MARGIN + 40, y - 6, 6, 1, 50, cw=48, shaded=(0,))
        eq(c, MARGIN + 360, y - 34, ["4 + 2 = 6 →  ", ("1", "")], size=15)
    else:
        draw_box(c, MARGIN + 30, y - 4, 280, 90)
        eq(c, MARGIN + 340, y - 50, ["Tomatoes now:  ", ("", "")], size=15)
    bottom(c, 8, 53)


L8_STRIPS = [("a.", "3 fourths", 3, 4), ("b.", "3 sevenths", 3, 7), ("c.", "4 fifths", 4, 5), ("d.", "2 sixths", 2, 6)]


def p55(c):
    y = top(c, "Lesson 8 Problem Set")
    y = q(c, y, "1.", ["Partition each strip equally, write the unit fraction inside each unit, and shade",
                       "the answer. Then write the fraction as a sum of unit fractions."])
    eq(c, MARGIN + 26, y - 6, ["Sample:  2 thirds = ", ("2", "3"), "     ", ("1", "3"), " + ", ("1", "3"), " = ", ("2", "3")],
       size=13)
    strip(c, MARGIN + 380, y + 8, 130, 28, 3, shaded=(0, 1), labels="unit")
    y -= 50
    for lab, name, a, n in L8_STRIPS:
        rich_line(c, MARGIN + 10, y - 16, [(lab, True), (f"  {name} =", False)], 13)
        if S():
            strip(c, MARGIN + 140, y - 2, 240, 30, n, labels="unit")
            eq(c, MARGIN + 140, y - 56, [("1", str(n)), " + "] * (a - 1) + [("1", str(n)), " = ", ("", str(n))], size=13)
        else:
            strip(c, MARGIN + 140, y - 2, 240, 30, 1)
            fr(c, MARGIN + 140, y - 56, "___  (sum of unit fractions)", size=13, bw=200)
        y -= 82
    y = rule(c, y + 6)
    y = q(c, y, "2.", ["Mr. Stevens bought *8* liters of soda. His guests drank *1* liter."])
    if S():
        strip(c, MARGIN + 40, y - 2, 320, 28, 8, shaded=(0,), labels="unit")
        y -= 40
    eq(c, MARGIN + 26, y - 10, ["a. Fraction they drank:  ", ("", "8" if S() else "")], size=14)
    eq(c, MARGIN + 286, y - 10, ["b. Fraction left:  ", ("", "8" if S() else "")], size=14)
    bottom(c, 8, 55)


CH8 = [("a.", "9", "5", "1/9", "5/9"), ("b.", "7", "3", "1/7", "3/7"), ("c.", "5", "4", "1/5", "4/5"),
       ("d.", "6", "2", "1/6", "2/6"), ("e.", "8", "8", "1/8", "8/8")]


def star5(c, cx, cy):
    for k, a in enumerate((170, 128, 90, 52, 10)):
        rhombus(c, cx, cy, a, 50, shaded=k != 4)


def p56(c):
    y = top(c, "Lesson 8 Problem Set")
    y = q(c, y, "3.", ["Fill in the chart."])
    cw, pic_w, rh = [86, 96, 90, 90], 140, 92
    x = MARGIN + 10
    y = chart_heads(c, x, y, ["Total Number|of Equal Parts", "Shaded|Equal Parts", "Unit Fraction", "Fraction Shaded"],
                    cw, pic_w)
    chart_row(c, x, y, ["4", "3", "1/4", "3/4"], cw, pic_w, 70, simp_given=4)
    xx = x + pic_w
    for v, w in zip(["4", "3", "1/4", "3/4"], cw):
        if not S():
            if "/" in v:
                a, b = v.split("/")
                sfrac(c, xx + w / 2, y - 35, a, b, size=13)
            else:
                c.setFont("Sans-Bold", 14)
                c.drawCentredString(xx + w / 2, y - 40, v)
        xx += w
    c.setFont("Sans", 10)
    c.drawString(x + 4, y - 12, "Sample:")
    circle(c, x + 90, y - 38, 26, 4, shaded=(1, 2, 3))
    y -= 70
    for lab, a, b, u, f in CH8:
        chart_row(c, x, y, [a, b, u, f], cw, pic_w, rh, simp_given=1)
        c.setFont("Sans-Bold", 11)
        c.drawString(x + 4, y - 14, lab)
        cx = x + 40
        if lab == "a.":
            cells(c, cx + 10, y - 6, 19, [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 3), (3, 3)],
                  shaded=(0, 1, 3, 5, 6))
        elif lab == "b.":
            tri_down_row(c, cx - 6, y - 18, 24, 7, shaded=(0, 3, 6))
        elif lab == "c.":
            star5(c, cx + 48, y - 64)
        elif lab == "d.":
            hexagon(c, cx + 46, y - 46, 34, "tri6", shaded=(0, 1))
        else:
            c.setFillColor(SHADE)
            c.rect(cx + 14, y - 84, 72, 72, fill=1)
            c.setFillColor(black)
            for (a1, b1, a2, b2) in ((0, 0, 72, 72), (72, 0, 0, 72), (36, 0, 36, 72), (0, 36, 72, 36)):
                c.line(cx + 14 + a1, y - 12 - b1, cx + 14 + a2, y - 12 - b2)
        y -= rh
    bottom(c, 8, 56)


def petals(c, cx, cy, r, shaded):
    for k, (dx, dy) in enumerate(((-1, 1), (1, 1), (1, -1), (-1, -1))):
        c.setFillColor(SHADE if k in shaded else white)
        c.setLineWidth(1.4)
        c.circle(cx + dx * r * 0.95, cy + dy * r * 0.95, r, stroke=1, fill=1)
    c.setFillColor(black)
    c.setLineWidth(1)


def p57_mod(c):
    y = top(c, "Lesson 8 Exit Ticket")
    y = q(c, y, "1.", ["Partition the strip equally. Write the unit fraction inside each unit. Shade the",
                       "answer. Then write the fraction as a sum of unit fractions."])
    rich_line(c, MARGIN + 26, y - 20, [("2 fifths =", False)], 13)
    strip(c, MARGIN + 130, y - 4, 260, 32, 1)
    fr(c, MARGIN + 26, y - 64, "Sum of unit fractions: ___", bw=200)
    y -= 100
    y = rule(c, y)
    y = q(c, y, "2.", [""])
    circle(c, MARGIN + 90, y - 50, 56, 8, shaded=(4,), start=90)
    eq(c, MARGIN + 200, y - 20, ["a. Fraction shaded:  ", ("", "")], size=14)
    eq(c, MARGIN + 200, y - 80, ["b. Fraction not shaded:  ", ("", "")], size=14)
    y -= 140
    y = rule(c, y)
    y = q(c, y, "3.", ["Complete the chart."])
    cw, pic_w, rh = [86, 96, 90, 90], 120, 80
    x = MARGIN + 10
    y = chart_heads(c, x, y, ["Total Number|of Equal Parts", "Shaded|Equal Parts", "Unit Fraction", "Fraction Shaded"],
                    cw, pic_w)
    chart_row(c, x, y, ["4", "2", "1/4", "2/4"], cw, pic_w, rh)
    petals(c, x + 60, y - 40, 16, (0, 2))
    bottom(c, 8, 57)


def p57_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Shade *2 fifths*. Then add the unit fractions."])
        strip(c, MARGIN + 40, y - 4, 280, 34, 5, labels="unit")
        eq(c, MARGIN + 40, y - 70, [("1", "5"), " + ", ("1", "5"), " = ", ("", "5")], size=16)
        return y - 96
    exit_simplified(c, 8, 57, lesson)


# ================================================================== LESSON 9

def p59(c):
    y = top(c, "Lesson 9 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Robert ate *half* of the applesauce. He split the rest equally into *2* bowls for",
                     "his mother and sister. Robert said, \"I ate 1 half, and each of you gets 1 half.\"",
                     "Do you agree with Robert? Why or why not?"])
    if S():
        strip(c, MARGIN + 40, y - 6, 320, 50, 4, shaded=(0, 1))
        for k, v in enumerate(("Robert", "Robert", "mother", "sister")):
            c.setFont("Sans", 11)
            c.drawCentredString(MARGIN + 80 + k * 80, y - 72, v)
        frames(c, MARGIN + 30, y - 110, ["Robert ate 2 fourths = 1 half.", "Mother gets 1 ___ .   Sister gets 1 ___ .",
                                         "Do I agree?  yes / no"], bw=70)
    else:
        draw_box(c, MARGIN + 30, y - 4, 330, 100, "applesauce")
        frames(c, MARGIN + 30, y - 130, ["Robert ate ___ .  Mother gets ___ .  Sister gets ___ .",
                                         "I ___ with Robert because ___"], bw=70)
    bottom(c, 9, 59)


def p60(c):
    y = top(c, "Lesson 9 Application Problem")
    y = q(c, y, "", ["*Extension:*"])
    for t in ("What fraction of the applesauce did his mother get?",
              "What fraction of the applesauce did Robert's sister eat?"):
        y = q(c, y, "•", [t])
        if S():
            strip(c, MARGIN + 40, y - 4, 280, 40, 4, shaded=(0, 1))
            eq(c, MARGIN + 350, y - 30, ["= ", ("1", "")], size=16)
        else:
            draw_box(c, MARGIN + 30, y - 4, 300, 100)
            eq(c, MARGIN + 350, y - 60, ["= ", ("", "")], size=16)
        y -= 150
    bottom(c, 9, 60)


MATCH = ["2 thirds", "6 sevenths", "4 fifths", "8 ninths", "1 half", "5 sixths", "7 eighths", "3 fourths"]


def l_shape7(c, x, y, cell):
    cells(c, x, y, cell, [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3)], shaded=(2,))


def p61(c):
    y = top(c, "Lesson 9 Problem Set")
    y = q(c, y, "", ["Whisper the fraction of the shape that is shaded. Then match the shape to",
                     "the amount that is *not* shaded."])
    y -= 6
    row_h = 66
    for k in range(8):
        yy = y - k * row_h
        rich_line(c, MARGIN, yy - 14, [(f"{k + 1}.", True)], 13)
        cx = MARGIN + 80
        if k == 0:
            tri2_tall = [(cx, yy - 54), (cx + 50, yy - 54), (cx + 25, yy)]
            _poly(c, tri2_tall, white)
            _poly(c, [(cx + 25, yy), (cx + 50, yy - 54), (cx + 25, yy - 54)], SHADE, lw=1.2)
        elif k == 1:
            rgrid(c, cx, yy, 2, 2, 26, shaded=(1,))
        elif k == 2:
            big_tri9(c, cx - 4, yy, 66, shaded=(0,))
        elif k == 3:
            hexagon(c, cx + 30, yy - 28, 30, "tri6", shaded=(0,))
        elif k == 4:
            tri_row(c, cx - 4, yy - 46, 34, 5, shaded=(1,))
        elif k == 5:
            for j, a in enumerate((210, 90, 330)):
                rhombus(c, cx + 34, yy - 30, a, 40, shaded=j == 0)
        elif k == 6:
            rgrid(c, cx, yy - 2, 8, 1, 52, cw=9, shaded=(5,))
        else:
            l_shape7(c, cx + 4, yy + 4, 14)
        c.setFont("Sans-Bold", 9)
        c.circle(MARGIN + 190, yy - 26, 3, fill=1)
        if S():
            fr(c, MARGIN + 210, yy - 32, "not shaded: ___", size=12, bw=80)
        c.circle(W - MARGIN - 130, yy - 26, 3, fill=1)
        rich_line(c, W - MARGIN - 120, yy - 31, [(MATCH[k], True)], 14)
    bottom(c, 9, 61)


def p62(c):
    y = top(c, "Lesson 9 Problem Set")
    for lab, s, n in (("9.  a.", "eighths", 8), ("b.", "ninths", 9), ("c.", "twelfths", 12)):
        rich_line(c, MARGIN + (0 if "9" in lab else 26), y, [(lab, True)], 13.5)
        fr(c, MARGIN + 60, y, f"How many {s} are in 1 whole?  ___", size=14, bw=60)
        if S():
            strip(c, MARGIN + 380, y + 12, 130, 16, n)
        y -= 34
    y -= 6
    y = rule(c, y)
    y = q(c, y, "10.", ["Each strip is 1 whole. Write a fraction to label the shaded and unshaded parts."])
    for n in (5, 7, 11):
        w = 300
        strip(c, MARGIN + 40, y - 4, w, 34, n, shaded=(0,))
        yb = y - 44
        for (x0, x1) in ((MARGIN + 40, MARGIN + 40 + w / n), (MARGIN + 40 + w / n, MARGIN + 40 + w)):
            c.line(x0 + 2, yb, x0 + 2, yb - 6)
            c.line(x1 - 2, yb, x1 - 2, yb - 6)
            c.line(x0 + 2, yb - 6, x1 - 2, yb - 6)
            c.line((x0 + x1) / 2, yb - 6, (x0 + x1) / 2, yb - 12)
        sfrac(c, MARGIN + 40 + w / n / 2, yb - 32, "1" if S() else "", str(n) if S() else "", size=12)
        sfrac(c, MARGIN + 40 + w / n + (w - w / n) / 2, yb - 32, "", str(n) if S() else "", size=12)
        y -= 100
    y = rule(c, y + 10)
    y = q(c, y, "11.", ["Avanti read *1 sixth* of her book. What fraction has she *not* read yet?"])
    if S():
        strip(c, MARGIN + 40, y - 4, 240, 30, 6, shaded=(0,))
        eq(c, MARGIN + 320, y - 24, ["Not read:  ", ("", "6")], size=15)
    else:
        draw_box(c, MARGIN + 30, y - 4, 260, 60)
        eq(c, MARGIN + 320, y - 34, ["Not read:  ", ("", "")], size=15)
    bottom(c, 9, 62)


def p63_mod(c):
    y = top(c, "Lesson 9 Exit Ticket")
    rich_line(c, MARGIN, y, [("1.", True), ("  Write the fraction that is ", False), ("not", True), (" shaded.", False)], 13.5)
    rich_line(c, MARGIN + 290, y, [("2.", True), ("  There are ___ sixths in 1 whole.", False)], 13.5)
    circle(c, MARGIN + 90, y - 80, 56, 8, shaded=(2,), start=90)
    sfrac(c, MARGIN + 200, y - 80, "", "", size=16)
    y -= 160
    y = rule(c, y)
    y = q(c, y, "3.", ["The fraction strip is 1 whole. Write fractions for the shaded and unshaded parts."])
    strip(c, MARGIN + 100, y - 4, 200, 40, 4, shaded=(3,))
    sfrac(c, MARGIN + 175, y - 80, "", "", size=14)
    sfrac(c, MARGIN + 275, y - 80, "", "", size=14)
    c.setFont("Sans", 10)
    c.drawCentredString(MARGIN + 175, y - 54, "unshaded")
    c.drawCentredString(MARGIN + 275, y - 54, "shaded")
    y -= 120
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Justin has not mowed ", ("9", "10"), " of his lawn. What part is mowed?"], size=13)
    draw_box(c, MARGIN + 30, y - 30, 300, 70)
    eq(c, MARGIN + 360, y - 64, ["Mowed:  ", ("", "")], size=15)
    bottom(c, 9, 63)


def p63_simp(c):
    def lesson(c, y):
        y = q(c, y, "3.", ["Label the shaded and unshaded parts."])
        strip(c, MARGIN + 60, y - 4, 240, 40, 4, shaded=(3,))
        eq(c, MARGIN + 340, y - 14, ["Shaded:  ", ("1", "")], size=15)
        eq(c, MARGIN + 340, y - 54, ["Unshaded:  ", ("", "4")], size=15)
        return y - 84
    exit_simplified(c, 9, 63, lesson)


# ================================================================== LESSON 10

def p65(c):
    y = top(c, "Lesson 10 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["For breakfast, Mr. Schwartz spent *1 sixth* of his money on coffee and *1 sixth*",
                     "on a bagel. What fraction of his money did he spend on breakfast?"])
    strip(c, MARGIN + 40, y - 6, 320, 44, 6, labels="unit" if S() else None, shaded=(0, 1) if S() else ())
    if S():
        c.setFont("Sans", 10)
        c.drawCentredString(MARGIN + 40 + 320 / 12, y - 64, "coffee")
        c.drawCentredString(MARGIN + 40 + 320 / 12 * 3, y - 64, "bagel")
    y -= 100
    eq(c, MARGIN + 30, y, [("1", "6"), " + ", ("1", "6"), " = ", ("", "6" if S() else "")], size=17)
    bottom(c, 10, 65)


def p67(c):
    y = top(c, "Lesson 10 Problem Set")
    y = q(c, y, "", ["Label the unit fractions in each figure. Complete the number bond and write",
                     "an equation to show the whole decomposed into unit fractions."])
    c.setFont("Sans", 11)
    c.drawString(MARGIN, y, "Sample:")
    rgrid(c, MARGIN + 50, y - 10, 2, 2, 28, cw=40)
    for k in range(4):
        sfrac(c, MARGIN + 70 + (k % 2) * 40, y - 24 - (k // 2) * 28, 1, 4, size=10, bold=False)
    bond(c, MARGIN + 230, y - 4, "1", ["1/4"] * 4, r=15, spread=36)
    eq(c, MARGIN + 340, y - 50, [("1", "4"), "+", ("1", "4"), "+", ("1", "4"), "+", ("1", "4"), "= 1"], size=12)
    y -= 96
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("1.", True)], 13.5)
    circle(c, MARGIN + 80, y - 40, 40, 3, start=90)
    bond(c, MARGIN + 230, y - 4, "1", ["1/3" if S() else ""] * 3, r=16, spread=42)
    eq(c, MARGIN + 330, y - 50, [("1" if S() else "", "3" if S() else ""), "+", ("", ""), "+", ("", ""), "= 1"], size=13)
    y -= 96
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("2.", True)], 13.5)
    rgrid(c, MARGIN + 30, y - 6, 3, 2, 30, cw=40)
    bond(c, MARGIN + 260, y - 4, "1", ["1/6" if S() else ""] + [""] * 5, r=15, spread=34)
    y -= 92
    eq(c, MARGIN + 30, y, [("", ""), "+", ("", ""), "+", ("", ""), "+", ("", ""), "+", ("", ""), "+", ("", ""), "= 1"],
       size=13)
    y -= 40
    y = rule(c, y)
    y = q(c, y, "3.", ["Draw a number bond to show *1* whole decomposed into *fifths* using unit fractions.",
                       "Then write an equation that represents the number bond."])
    if S():
        bond(c, MARGIN + 160, y - 6, "1", ["1/5"] + [""] * 4, r=15, spread=38)
        eq(c, MARGIN + 290, y - 56, [("1", "5"), "+", ("", "5"), "+", ("", "5"), "+", ("", "5"), "+", ("", "5"), "= 1"],
           size=12)
    else:
        draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 80)
    bottom(c, 10, 67)


def p68(c):
    y = top(c, "Lesson 10 Problem Set")
    y = q(c, y, "", ["Label the unit fractions. Draw a number bond and write an equation to show",
                     "the *shaded part* decomposed into unit fractions."])
    c.setFont("Sans", 11)
    c.drawString(MARGIN, y, "Sample:")
    rgrid(c, MARGIN + 50, y - 10, 4, 2, 24, cw=30, shaded=(0, 1, 2, 3, 7))
    bond(c, MARGIN + 260, y - 4, "5/8", ["1/8"] * 5, r=14, spread=32)
    eq(c, MARGIN + 360, y - 50, [("1", "8"), "+", ("1", "8"), "+", ("1", "8"), "+", ("1", "8"), "+", ("1", "8"), "=",
                                 ("5", "8")], size=10)
    y -= 100
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("4.", True)], 13.5)
    rgrid(c, MARGIN + 30, y - 6, 2, 2, 40, shaded=(1, 2, 3))
    if S():
        bond(c, MARGIN + 260, y - 4, "3/4", ["1/4", "", ""], r=16, spread=44)
        eq(c, MARGIN + 360, y - 60, [("1", "4"), "+", ("", "4"), "+", ("", "4"), "=", ("3", "4")], size=13)
    else:
        draw_box(c, MARGIN + 150, y - 2, W - 2 * MARGIN - 150, 90, "number bond and equation")
    y -= 110
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("5.", True)], 13.5)
    rgrid(c, MARGIN + 30, y - 6, 3, 2, 22, cw=48, shaded=(2, 4, 5))
    if S():
        bond(c, MARGIN + 260, y - 4, "3/6", ["1/6", "", ""], r=16, spread=44)
        eq(c, MARGIN + 360, y - 60, [("1", "6"), "+", ("", "6"), "+", ("", "6"), "=", ("3", "6")], size=13)
    else:
        draw_box(c, MARGIN + 190, y - 2, W - 2 * MARGIN - 190, 90, "number bond and equation")
    y -= 110
    y = rule(c, y)
    rich_line(c, MARGIN, y, [("6.", True)], 13.5)
    eq(c, MARGIN + 26, y, ["Draw a figure in thirds. Shade ", ("2", "3"), " of it."], size=13)
    y = q(c, y - 24, "", ["Draw a number bond and write an equation for the *shaded part*."])
    if S():
        strip(c, MARGIN + 40, y - 4, 210, 40, 3, guides=True)
        bond(c, MARGIN + 340, y - 4, "2/3", ["", ""], r=16, spread=50)
        eq(c, MARGIN + 40, y - 80, [("1", "3"), "+", ("1", "3"), "=", ("", "")], size=14)
    else:
        draw_box(c, MARGIN + 30, y - 4, W - 2 * MARGIN - 30, 110)
    bottom(c, 10, 68)


def p69_mod(c):
    y = top(c, "Lesson 10 Exit Ticket")
    y = q(c, y, "1.", ["Label the unit fractions. Complete the number bond and write an equation",
                       "to show the whole decomposed into unit fractions."])
    rgrid(c, MARGIN + 40, y - 6, 4, 1, 100, cw=26)
    bond(c, MARGIN + 290, y - 6, "1", ["", "", "", ""], r=17, spread=44)
    fr(c, MARGIN + 30, y - 130, "Equation: ___", bw=250)
    y -= 160
    y = rule(c, y)
    y = q(c, y, "2.", ["Label the unit fractions. Draw a number bond and write an equation to show",
                       "the decomposition of the *shaded part* into unit fractions."])
    rgrid(c, MARGIN + 40, y - 6, 3, 2, 50, cw=50, shaded=(0, 1, 2, 3, 4))
    draw_box(c, MARGIN + 230, y - 4, W - 2 * MARGIN - 230, 110, "number bond")
    fr(c, MARGIN + 30, y - 140, "Equation: ___", bw=250)
    bottom(c, 10, 69)


def p69_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Label each part. Finish the number bond."])
        rgrid(c, MARGIN + 40, y - 6, 4, 1, 90, cw=26)
        for k in range(4):
            sfrac(c, MARGIN + 53 + k * 26, y - 50, 1, "", size=11, bold=False)
        bond(c, MARGIN + 300, y - 6, "1", ["1/4", "", "", ""], r=16, spread=42)
        return y - 110
    exit_simplified(c, 10, 69, lesson)


# ================================================================== build

PAGES = [p3, p4, p5, p6, (p7_mod, p7_simp), p9, p11, p12, (p13_mod, p13_simp), p15, p17, p18, (p19_mod, p19_simp),
         p21, p23, p24, (p25_mod, p25_simp), p27, p29, p30, (p31_mod, p31_simp), p35, p37, p38, p39,
         (p41_mod, p41_simp), p47, p49, p50, (p51_mod, p51_simp), p53, p55, p56, (p57_mod, p57_simp), p59, p60, p61,
         p62, (p63_mod, p63_simp), p65, p67, p68, (p69_mod, p69_simp)]


def build(simp, out):
    M.simp = simp
    c = canvas.Canvas(out, pagesize=letter)
    c.setTitle(f"Grade 3 Module 5 Lessons 1-10 – {'Simplified' if simp else 'Modified'}")
    for p in PAGES:
        f = (p[1] if simp else p[0]) if isinstance(p, tuple) else p
        f(c)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    build(False, "G3_M5_L1-10_Modified.pdf")
    build(True, "G3_M5_L1-10_Simplified.pdf")
