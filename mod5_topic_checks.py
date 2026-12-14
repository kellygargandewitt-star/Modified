"""Grade 3 Module 5 Topic A-E TEKS Progress Checks (computer tests).
COMPUTER HELPER (all choices listed 1st-4th in the computer's order) + SIMPLIFIED paper version (2 choices).

Run: python3 mod5_topic_checks.py -> G3_M5_Topic{A..E}_Check_{Helper,Simplified}.pdf
"""
from reportlab.lib.colors import black, white

from modified_test_kit import SOFT, choice_boxes
from test_builder import *  # noqa: F401,F403
from test_builder import T
from fraction_kit import GUIDE, SHADE, circle, eq, rgrid, sfrac, strip  # after * import
from mod5_checks import H, S, frame, tick_line

T.unit, T.mod = "3 • 5", "Module 5"
RIGHT = W - MARGIN


def note(c, y, text):
    rich_line(c, MARGIN, y, [(text, False)], 13)


def vstrip(c, x, y, w, h, n, shaded):
    """Vertical strip cut into n stacked parts; bottom `shaded` parts shaded."""
    for k in range(n):
        c.setFillColor(SHADE if k >= n - shaded else white)
        c.rect(x, y - (k + 1) * h / n, w, h / n, stroke=1, fill=1)
    c.setFillColor(black)
    c.setLineWidth(1.5)
    c.rect(x, y - h, w, h)
    c.setLineWidth(1)


def line_n(c, x, y, w, n, dot=None, below=None, above=None, size=12):
    """Number line 0..1 in n parts. below/above: {i: 'a/b' or text}."""
    below, above = below or {}, above or {}
    ticks = []
    tick_line(c, x, y, w, [(i / n, None) for i in range(n + 1)])
    for d, lab in ((below, -22), (above, 26)):
        for i, v in d.items():
            px = x + i * w / n
            if v is None:
                sfrac(c, px, y + lab, "", "", size=size)
            elif "/" in v:
                a, b = v.split("/")
                sfrac(c, px, y + lab, a, b, size=size)
            else:
                c.setFont("Sans-Bold", size + 1)
                c.drawCentredString(px, y + lab - 5, v)
    if dot is not None:
        c.circle(x + dot * w / n, y, 5, fill=1)
    return ticks


def model_rows(c, y, models, label_ok=True, h=62, gap=10):
    """Select-all with pictures: each row = picture + 'yes  no'."""
    for k, (lab, pic) in enumerate(models):
        top = y - k * (h + gap)
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN + 20, top - h, W - 2 * MARGIN - 40, h, 8)
        c.setStrokeColor(black)
        c.setFont("Sans-Bold", 12)
        c.drawString(MARGIN + 32, top - h / 2 - 4, lab)
        pic(c, MARGIN + 90, top - 6, h - 12)
        rich_line(c, RIGHT - 130, top - h / 2 - 6, [("yes    no", True)], 16)
    return y - len(models) * (h + gap)


# ================================================================ TOPIC A

def a1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("A string is ", False), ("20", True), (" inches long. Each piece is ", False), ("5", True),
                         (" inches.", False)], [("What fraction is each piece?", False)]],
              H("Alex has a string that is 20 inches long. She cuts it into pieces that are",
                "each 5 inches long. What fractional unit is each piece of string?"))
    x0 = MARGIN + 40
    for k in range(4):
        c.setLineWidth(5)
        c.line(x0 + k * 105 + 4, y - 30, x0 + (k + 1) * 105 - 4, y - 30)
        c.setLineWidth(1)
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(x0 + k * 105 + 52, y - 52, "5 in" if S() else "")
    c.setFont("Sans", 12)
    c.drawString(x0, y - 12, "20 inches")
    y -= 86
    y = do_this(c, y, [("Count the pieces. ", False), ("4 pieces → fourths", True), (".", False)] if S() else
                [("Find the number of pieces: ", False), ("20 ÷ 5", True), (".", False)])
    if S():
        frame(c, MARGIN + 20, y, "20 ÷ 5 = ___ pieces", bw=50)
        y -= 50
    else:
        frame(c, MARGIN + 20, y, "20 ÷ 5 = ___ pieces, so each piece is one-___ .", bw=60)
        y -= 50
    pick(c, y, "What fractional unit is each piece?", [("A", "one-fourth"), ("B", "one-fifth")],
         [(None, "one-half"), (None, "one-third"), (None, "one-fourth"), (None, "one-fifth")])
    foot(c, 1)


def pic_circle_strips(c, x, y, h):
    r = h / 2
    cx, cy = x + r, y - r
    c.saveState()
    p = c.beginPath()
    p.circle(cx, cy, r)
    c.clipPath(p, stroke=0)
    c.setFillColor(SHADE)
    c.rect(cx - r, cy + r - r / 4, 2 * r, r / 4, stroke=0, fill=1)
    c.setFillColor(black)
    for k in range(1, 8):
        c.line(cx - r, cy + r - k * r / 4, cx + r, cy + r - k * r / 4)
    c.restoreState()
    c.setLineWidth(1.5)
    c.circle(cx, cy, r)
    c.setLineWidth(1)


def pic_grid(c, x, y, h):
    rgrid(c, x, y - (h - 40) / 2, 4, 2, 20, cw=30, shaded=(0,))


def pic_oct(c, x, y, h):
    import math
    r = h / 2
    cx, cy = x + r, y - r
    pts = [(cx + r * math.cos(math.radians(22.5 + 45 * k)), cy + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    p = c.beginPath()
    p.moveTo(cx, cy)
    p.lineTo(*pts[5])
    p.lineTo(*pts[6])
    p.close()
    c.setFillColor(SHADE)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(black)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    c.drawPath(p)
    for pt in pts:
        c.line(cx, cy, *pt)


def pic_L(c, x, y, h):
    s = h / 3
    cells = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    for (i, j) in cells:
        c.setFillColor(SHADE if (i, j) == (1, 0) else white)
        c.rect(x + i * s, y - (j + 1) * s, s, s, stroke=1, fill=1)
    c.setFillColor(black)


def pic_uneven(c, x, y, h):
    widths = [0.09, 0.15, 0.11, 0.08, 0.1, 0.22, 0.03, 0.1]
    strip(c, x, y - (h - 34) / 2, 280, 34, 8, shaded=(3,), widths=[w / sum(widths) for w in widths])


def a2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Which models show ", False), ("1 eighth", True), (" shaded?", False)],
                        [("Pick ", False), ("3", True), (".", False)]],
              H("Which models correctly show 1 eighth shaded? Select the three correct answers."))
    y = do_this(c, y, [("1 eighth: ", False), ("8 EQUAL parts", True), (" and 1 shaded.", False)])
    if not S():
        note(c, y + 4, "On the computer, the models are in this order (check 3 boxes):")
        y -= 16
    labs = ("1st", "2nd", "3rd", "4th", "5th") if not S() else ("A", "B", "C", "D", "E")
    model_rows(c, y - 4, list(zip(labs, (pic_circle_strips, pic_grid, pic_oct, pic_L, pic_uneven))), h=74, gap=8)
    if S():
        note(c, 96, "Circle yes for 3 models. Are all 8 parts the SAME size?")
    foot(c, 2)


def a3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Daniella shares a granola bar ", False), ("equally", True)],
                        [("with Austin and Ramona.", False)], [("What fraction does each person get?", False)]],
              H("Daniella cuts her granola bar into equal pieces for herself, Austin, and Ramona",
                "to share. What fraction of the granola bar does each person get?"))
    strip(c, MARGIN + 60, y - 10, 360, 50, 3 if S() else 1)
    if S():
        c.setFont("Sans-Bold", 12)
        for k, nm in enumerate(("Daniella", "Austin", "Ramona")):
            c.drawCentredString(MARGIN + 120 + k * 120, y - 78, nm)
    y -= 110
    y = do_this(c, y, [("Count the people: ", False), ("Daniella + 2 friends = 3", True)])
    frame(c, MARGIN + 20, y, "3 people → 3 equal parts → 1 ___", bw=90)
    pick(c, y - 50, "What fraction does each person get?", [("A", "1 fourth"), ("B", "1 third")],
         [(None, "1 half"), (None, "1 third"), (None, "2 thirds"), (None, "1 fourth")])
    foot(c, 3)


def a4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Match each fraction to its shape.", False)]],
              H("Match each fraction with the matching shape."))
    xs = (MARGIN + 30, MARGIN + 150, MARGIN + 260, MARGIN + 430)
    names = ("A", "B", "C", "D") if S() else ("1st", "2nd", "3rd", "4th")
    circle(c, xs[0] + 40, y - 50, 40, 8, shaded=(0,))
    rgrid(c, xs[1], y - 10, 2, 2, 38, shaded=(0,))
    strip(c, xs[2], y - 30, 150, 34, 6, shaded=(0,))
    c.setFillColor(SHADE)
    p = c.beginPath()
    p.moveTo(xs[3] + 50, y - 90)
    p.lineTo(xs[3] + 50, y - 30)
    p.lineTo(xs[3] + 100, y - 90)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(black)
    p = c.beginPath()
    p.moveTo(xs[3], y - 90)
    p.lineTo(xs[3] + 50, y - 30)
    p.lineTo(xs[3] + 100, y - 90)
    p.close()
    c.drawPath(p)
    c.line(xs[3] + 50, y - 30, xs[3] + 50, y - 90)
    for k, x in enumerate((xs[0] + 40, xs[1] + 38, xs[2] + 75, xs[3] + 50)):
        c.setFont("Sans-Bold", 14)
        c.drawCentredString(x, y - 116, names[k])
        if S():
            c.setFont("Sans", 11)
            c.drawCentredString(x, y - 132, f"{(8, 4, 6, 2)[k]} equal parts")
    y -= 160
    if not S():
        note(c, y + 14, "On the computer, the shapes are in the order shown (1st–4th).")
        y -= 10
    y = do_this(c, y - 6, [("Count the ", False), ("equal parts", True), (": 2 half, 4 fourth, 6 sixth, 8 eighth", False)])
    for k, f in enumerate(("1 half", "1 fourth", "1 eighth", "1 sixth")):
        frame(c, MARGIN + 40, y - k * 46, f"{f}  →  shape ___", bw=60)
    foot(c, 4)


def a5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("Square A and Square B are the ", False), ("same size", True), (".", False)],
                        [("Compare the size of their parts.", False)]],
              H("Square A and Square B are the same size. Select from the drop-down list to",
                "correctly complete the statement."))
    c.setFont("Sans-Bold", 14)
    c.drawCentredString(MARGIN + 130, y - 4, "Square A")
    c.drawCentredString(MARGIN + 330, y - 4, "Square B")
    rgrid(c, MARGIN + 70, y - 14, 2, 2, 60, shaded=(0,) if S() else ())
    x0, y0, s = MARGIN + 270, y - 14, 120
    if S():
        c.setFillColor(SHADE)
        p = c.beginPath()
        p.moveTo(x0, y0)
        p.lineTo(x0 + s, y0)
        p.lineTo(x0 + s / 2, y0 - s / 2)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.setFillColor(black)
    c.setLineWidth(1.5)
    c.rect(x0, y0 - s, s, s)
    c.setLineWidth(1)
    c.line(x0, y0, x0 + s, y0 - s)
    c.line(x0 + s, y0, x0, y0 - s)
    if S():
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(MARGIN + 130, y - 154, "4 equal parts = fourths")
        c.drawCentredString(MARGIN + 330, y - 154, "4 equal parts = fourths")
    y -= 180
    y = do_this(c, y, [("Same whole + same number of parts → ", False), ("same size", True)])
    if S():
        rich_line(c, MARGIN, y, [("The area of each part in Square A has ___ each part in Square B.", True)], 15)
        choice_boxes(c, y - 24, [("A", "the same area as"), ("B", "more area than")], size=20, h=56, gap=18)
    else:
        frame(c, MARGIN + 10, y, "The area of each part in Square A has ___", bw=140, size=14)
        frame(c, MARGIN + 10, y - 30, "each part in Square B.", size=14)
        note(c, y - 74, "On the computer: open the drop-down list and pick the answer that matches.")
    foot(c, 5)


# ================================================================ TOPIC B

def b1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Andre says this model shows ", False), ("1/3", True), (". Is he right?", False)]],
              H("Andre draws the fraction model shown. He claims that the model represents 1/3.",
                "Select an answer from each drop-down list to correctly complete the sentence."))
    x0, y0, w, h = MARGIN + 150, y - 10, 90, 110
    c.setFillColor(SHADE)
    p = c.beginPath()
    p.moveTo(x0, y0)
    p.lineTo(x0 + w, y0 - h)
    p.lineTo(x0, y0 - h)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(black)
    c.setLineWidth(1.5)
    c.rect(x0, y0 - h, 2 * w, h)
    c.setLineWidth(1)
    c.line(x0 + w, y0, x0 + w, y0 - h)
    c.line(x0, y0, x0 + w, y0 - h)
    c.line(x0 + w, y0, x0 + 2 * w, y0 - h)
    if S():
        c.setFont("Sans-Bold", 14)
        for k, (dx, dy) in enumerate(((22, -80), (62, -30), (112, -80), (152, -30))):
            c.drawCentredString(x0 + dx, y0 + dy, str(k + 1))
    y -= 140
    y = do_this(c, y, [("Count the ", False), ("equal parts", True), (". 1/3 needs 3 equal parts.", False)])
    if S():
        frame(c, MARGIN + 20, y, "The model has ___ equal parts. It shows 1/___ .", bw=44)
        y -= 50
        choice_boxes(c, y, [("A", "Incorrect. The model shows 1/4."), ("B", "Correct. The model shows 1/3.")],
                     size=18, h=56, gap=18)
    else:
        frame(c, MARGIN + 10, y, "Andre's claim is ___ because a model of 1/3", bw=90, size=14)
        frame(c, MARGIN + 10, y - 36, "should have 1 equal ___ and 3 equal ___ .", bw=100, size=14)
        note(c, y - 80, "On the computer: 3 drop-down lists. Pick one answer from each.")
    foot(c, 1)


def b2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Each strip is ", False), ("1 whole", True), (". Write the fraction", False)],
                        [("shaded and unshaded.", False)]],
              H("Each fraction strip below represents 1 whole. Drag a fraction to each box to",
                "show the fraction of each whole that is shaded and unshaded."))
    if not S():
        note(c, y, "Fraction tiles:  1/2  1/3  2/3  1/4  2/4  3/4  1/6  2/6  3/6  4/6  5/6")
        y -= 24
    for k, (n, sh) in enumerate(((6, 4), (4, 1))):
        rich_line(c, MARGIN, y - 20, [(("a.", "b.")[k], True)], 15)
        strip(c, MARGIN + 60, y - 4, 360, 46, n, shaded=range(sh))
        if S():
            frame(c, MARGIN + 60, y - 84, f"Shaded:  ___/{n}        Unshaded:  ___/{n}", bw=40)
        else:
            frame(c, MARGIN + 60, y - 84, "Shaded:  ___        Unshaded:  ___", bw=50)
        y -= 140
    y = do_this(c, y, [("Bottom = ", False), ("all the parts", True), (". Top = parts you count.", False)])
    foot(c, 2)


def b3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Dwayne uses ", False), ("2/6", True), (" of a jar for pasta.", False)],
                        [("He uses the rest for pizza. How much for pizza?", False)]],
              H("Dwayne uses 2/6 of a jar of tomato sauce for his pasta. He uses the rest to",
                "make pizza. What fraction of a jar of tomato sauce did Dwayne use for his pizza?"))
    vstrip(c, MARGIN + 60, y - 4, 80, 132, 6, 2 if S() else 0)
    if S():
        c.setFont("Sans", 12)
        c.drawString(MARGIN + 150, y - 118, "← pasta (2/6)")
        c.drawString(MARGIN + 150, y - 46, "← pizza (the rest)")
    y = do_this(c, y - 152, [("Whole jar = ", False), ("6/6", True), (". Take away the pasta part.", False)])
    frame(c, MARGIN + 20, y, "6/6 − 2/6 = ___/6", bw=50)
    pick(c, y - 50, "How much sauce for pizza?", [("A", "2/6"), ("B", "4/6")],
         [(None, "6/6"), (None, "4/6"), (None, "2/6"), (None, "2/4")])
    foot(c, 3)


def b4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Chloe shares ", False), ("6", True), (" stickers with herself and ", False), ("5", True),
                         (" friends.", False)], [("What fraction does each person get?", False)]],
              H("Chloe has 6 stickers. She shares them equally among herself and her 5 friends.",
                "What fraction of the total stickers will each person get?"))
    for k in range(6):
        cx = MARGIN + 70 + k * 64
        c.setStrokeColor(SOFT)
        c.roundRect(cx - 26, y - 70, 52, 60, 8)
        c.setStrokeColor(black)
        c.setFillColor(SHADE)
        c.circle(cx, y - 34, 12, fill=1)
        c.setFillColor(black)
        if S():
            c.setFont("Sans", 10)
            c.drawCentredString(cx, y - 84, "Chloe" if k == 0 else f"friend {k}")
    y -= 120
    y = do_this(c, y, [("People: ", False), ("Chloe + 5 friends = 6", True), (". Each gets 1 of 6.", False)])
    pick(c, y, "What fraction does each person get?", [("A", "1/6"), ("B", "1/5")],
         [(None, "1/6"), (None, "5/6"), (None, "1/5"), (None, "6/1")])
    foot(c, 4)


def b5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("A cake has ", False), ("4", True), (" equal pieces. Phil and Liz", False)],
                        [("share it equally. What fraction does each get?", False)]],
              H("A cake is divided into 4 equal pieces. Phil and Liz share the whole cake",
                "equally. What fraction of the whole cake does each person get?"))
    rgrid(c, MARGIN + 120, y - 6, 2, 2, 60, cw=100, shaded=(0, 2) if S() else ())
    if S():
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(MARGIN + 170, y - 142, "Phil")
        c.drawCentredString(MARGIN + 270, y - 142, "Liz")
    y -= 170
    y = do_this(c, y, [("4 pieces ÷ 2 people = ", False), ("2 pieces each", True), (".", False)])
    frame(c, MARGIN + 20, y, "Each person gets ___/4", bw=50)
    pick(c, y - 50, "What fraction does each person get?", [("A", "1/4"), ("B", "2/4")],
         [(None, "1/4"), (None, "2/4"), (None, "3/4"), (None, "4/4")])
    foot(c, 5)


# ================================================================ TOPIC C

def c1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Which comparison is ", False), ("true", True), ("?", False)]],
              H("Which comparison is true?"))
    if S():
        for k, (lab, n) in enumerate((("1/6", 6), ("1/2", 2), ("1/3", 3))):
            c.setFont("Sans-Bold", 14)
            c.drawString(MARGIN + 20, y - 26 - k * 46, lab)
            strip(c, MARGIN + 70, y - 6 - k * 46, 360, 34, n, shaded=(0,))
        y -= 166
    y = do_this(c, y, [("Same whole: ", False), ("more parts → smaller pieces", True), (".", False)])
    pick(c, y, "Which comparison is true?", [("A", "1/6 < 1/2"), ("B", "1/6 > 1/2")],
         [(None, "1/6 < 1/2"), (None, "1/3 < 1/6"), (None, "1/6 > 1/2"), (None, "1/3 = 1/2")])
    foot(c, 1)


def c2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Same book. Rachel reads ", False), ("1/2", True), (". Lola reads ", False), ("1/3", True),
                         (".", False)], [("Which is true?", False)]],
              H("Rachel and Lola are reading the same book. Rachel reads 1/2 of the book.",
                "Lola reads 1/3 of the book. Which statement is true?"))
    if S():
        for k, (lab, n) in enumerate((("Rachel 1/2", 2), ("Lola 1/3", 3))):
            c.setFont("Sans-Bold", 13)
            c.drawString(MARGIN + 10, y - 26 - k * 50, lab)
            strip(c, MARGIN + 110, y - 6 - k * 50, 340, 36, n, shaded=(0,))
        y -= 116
    y = do_this(c, y, [("Halves are ", False), ("bigger", True), (" than thirds.", False)])
    pick(c, y, "Which statement is true?",
         [("A", "Lola read more because 1/3 is equal to 1/2."), ("B", "Rachel read more because 1/2 is more than 1/3.")],
         [(None, "Same amount – they read the same book."), (None, "Same amount because 1/2 is equal to 1/3."),
          (None, "Lola read more because 1/3 is equal to 1/2."), (None, "Rachel read more because 1/2 is more than 1/3.")],
         size2=15, size4=13)
    foot(c, 2)


def c3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Order the models from ", False), ("least", True), (" to ", False), ("greatest", True)],
                        [("amount of ", False), ("unshaded", True), (" (white) area.", False)]],
              H("Each rectangle is the same size and shape. Order the models from least to",
                "greatest amount of unshaded area. Drag one model into each box."))
    names = ("W", "X", "Y", "Z")
    specs = ((4, 2, (1, 2, 3, 5, 6, 7)), (3, 1, (1,)), (4, 1, (2, 3)), (3, 2, (1, 2, 4, 5)))
    for k, (cols, rows, sh) in enumerate(specs):
        x = MARGIN + 10 + k * 130
        rgrid(c, x, y - 6, cols, rows, 44 / rows, cw=110 / cols, shaded=sh)
        c.setFont("Sans-Bold", 14)
        c.drawCentredString(x + 55, y - 70, names[k] if S() else f"{('1st', '2nd', '3rd', '4th')[k]}")
        if S():
            c.setFont("Sans", 12)
            c.drawCentredString(x + 55, y - 88, "white: " + ("2/8", "2/3", "2/4", "2/6")[k])
    y -= 110
    y = do_this(c, y, [("All have ", False), ("2", True), (" white parts. ", False), ("More parts → smaller pieces", True),
                       (".", False)])
    if not S():
        note(c, y + 4, "On the computer, the models are in the order shown (1st–4th).")
        y -= 20
    frame(c, MARGIN + 10, y - 10, "Least: ___   ___   ___   ___ :Greatest", bw=60)
    foot(c, 3)


# ================================================================ TOPIC D

def d1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Fill in the number bond. Label the number line,", False)],
                        [("including 0 and 1.", False)]],
              H("Fill in the missing fraction in the number bond. Then label the missing",
                "fraction on the number line. Be sure to also label the fractions at 0 and 1.",
                "Move one fraction into each box."))
    note(c, y, "Fraction tiles:  0/4   1/4   2/4   3/4   4/4")
    from fraction_kit import bond
    bond(c, MARGIN + 90, y - 50, "1", ["3/4", ""], r=20, spread=70)
    line_n(c, MARGIN + 220, y - 110, 260, 4 if S() else 1, above={0: None, 4 if S() else 1: None},
           below={0: "0", 4 if S() else 1: "1"})
    if S():
        sfrac(c, MARGIN + 220 + 65, y - 110 - 26, "", "", size=13)
    else:
        line_n(c, MARGIN + 220, y - 110, 260, 4, below={1: None})
    y -= 190
    y = do_this(c, y, [("3/4 + ", False), ("1/4", True), (" = 4/4 = 1", False)])
    for k, t in enumerate(("Bond box: ___", "Box at 0: ___", "Box under the tick: ___", "Box at 1: ___")):
        frame(c, MARGIN + 40, y - k * 40, t, bw=60)
    foot(c, 1)


def d2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Which fraction does the point show?", False)]],
              H("A number line is shown. Which fraction does the point represent?"))
    line_n(c, MARGIN + 70, y - 50, 380, 6, dot=5, below={0: "0", 6: "1"},
           above={i: str(i) for i in range(1, 7)} if S() else None)
    if S():
        c.setFont("Sans", 11)
        c.drawString(MARGIN + 70, y - 96, "Count the jumps: 6 equal parts.")
    y -= 130
    y = do_this(c, y, [("Bottom = ", False), ("equal parts", True), (". Top = jumps to the point.", False)])
    pick(c, y, "Which fraction does the point represent?", [("A", "5/7"), ("B", "5/6")],
         [(None, "5/7"), (None, "5/6"), (None, "6/7"), (None, "6/6")])
    foot(c, 2)


def mini_line(c, x, y, w, n, labels, dot):
    tick_line(c, x, y, w, [(i / n, None) for i in range(n + 1)])
    for i, lab in enumerate(labels):
        if lab:
            px = x + i * w / n
            if "/" in lab:
                a, b = lab.split("/")
                sfrac(c, px, y + 20, a, b, size=10)
            else:
                c.setFont("Sans-Bold", 10)
                c.drawCentredString(px, y + 16, lab)
    c.circle(x + dot * w / n, y, 4.5, fill=1)
    c.setFont("Sans", 10)
    c.drawCentredString(x, y - 18, "0")
    c.drawCentredString(x + w, y - 18, "1")


def d3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Robin stops at the ", False), ("3/4", True), ("-mile mark of a 1-mile run.", False)],
                        [("Which number line shows the story?", False)]],
              H("Robin runs in a 1-mile fun run. She stops at the water station located at the",
                "3/4-mile mark to get a drink. Which number line represents the story and",
                "shows where Robin stops to get a drink?"))
    y = do_this(c, y, [("Check: ", False), ("4 equal parts", True), (", 0 at the start, dot on 3/4.", False)])
    lines = [(4, ["1/4", "2/4", "3/4", "4/4", "1"], 3), (4, ["0/4", "1/4", "2/4", "3/4", "4/4"], 3),
             (5, ["0/4", "1/4", "2/4", "3/4", "4/4", "1"], 3), (4, ["0/4", "1/4", "2/4", "3/4", "4/4"], 2)]
    show = [(("A", 1)), (("B", 3))] if S() else [(o, k) for k, o in enumerate(("1st", "2nd", "3rd", "4th"))]
    if not S():
        note(c, y + 4, "On the computer, the choices are in this order:")
        y -= 16
    for j, (lab, k) in enumerate(show):
        top = y - 6 - j * (110 if S() else 86)
        h = 96 if S() else 76
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN + 20, top - h, W - 2 * MARGIN - 40, h, 8)
        c.setStrokeColor(black)
        if len(lab) == 1:
            c.circle(MARGIN + 46, top - h / 2, 11)
        c.setFont("Sans-Bold", 13 if len(lab) == 1 else 11)
        c.drawCentredString(MARGIN + 46, top - h / 2 - 4.5, lab)
        n, labels, dot = lines[k]
        mini_line(c, MARGIN + 110, top - h / 2 - 4, 330, n, labels, dot)
    foot(c, 3)


def d4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("The models are the ", False), ("same size", True), (". Which is true?", False)]],
              H("The models shown are the same size. Each model is divided into equal-sized",
                "parts and is shaded to represent a fraction."))
    for k, sh in enumerate((4, 2)):
        c.setFont("Sans-Bold", 14)
        c.drawString(MARGIN + 20, y - 24 - k * 46, ("4/4", "2/4")[k])
        strip(c, MARGIN + 70, y - 6 - k * 46, 360, 34, 4, shaded=range(sh))
    y -= 110
    y = do_this(c, y, [("Same-size parts → ", False), ("more shaded parts is more", True), (".", False)])
    pick(c, y, "Which statement is true?",
         [("A", "4/4 > 2/4, because 4 of 4 parts is more than 2 of 4 parts."),
          ("B", "4/4 < 2/4, because fourths are smaller parts than halves.")],
         [(None, "4/4 > 2/4, because 4 out of 4 parts is more than 2 out of 4."),
          (None, "4/4 > 2/4, because fourths are larger parts than halves."),
          (None, "4/4 < 2/4, because fourths are smaller parts than halves."),
          (None, "4/4 < 2/4, because 4 out of 4 parts are less than 2 out of 4.")], size2=14, size4=12)
    foot(c, 4)


def d5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("Find the point that is ", False), ("5/8", True), (" foot from 0.", False)]],
              H("Select the point on the number line that represents a distance of 5/8 foot from 0."))
    x0, w = MARGIN + 50, 400
    tick_line(c, x0, y - 60, w, [(i / 8, None) for i in range(9)])
    for i in range(9):
        c.circle(x0 + i * w / 8, y - 60, 8)
        if S() and i:
            sfrac(c, x0 + i * w / 8, y - 94, str(i), "8", size=11)
    c.setFont("Sans-Bold", 12)
    c.drawCentredString(x0, y - 84, "0")
    c.drawCentredString(x0 + w + 34, y - 64, "1 foot")
    if S():
        for i in range(8):
            c.arc(x0 + i * w / 8, y - 70, x0 + (i + 1) * w / 8, y - 30, 20, 140)
    y -= 140
    y = do_this(c, y, [("8 equal parts. Count ", False), ("5 jumps", True), (" from 0.", False)])
    if S():
        frame(c, MARGIN + 20, y, "Circle the point at 5/8. It is ___ jumps from 0.", bw=40)
    else:
        frame(c, MARGIN + 20, y, "5/8 is ___ jumps from 0.", bw=40)
        note(c, y - 40, "On the computer: click the circle on that point.")
    foot(c, 5)


# ================================================================ TOPIC E

def e1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Same-size pies. Danica eats ", False), ("2/4", True), (". Vincent eats ", False), ("4/8", True),
                         (".", False)], [("Who eats more?", False)]],
              H("Danica and Vincent each buy a pie. Both pies are the same size. Danica eats",
                "2/4 of her pie and Vincent eats 4/8 of his pie. Who eats more pie? On paper,",
                "draw a number line to show how you know. Then, select your answer."))
    x0, w = MARGIN + 110, 340
    if S():
        line_n(c, x0, y - 40, w, 4, dot=2, below={0: "0/4", 1: "1/4", 2: "2/4", 3: "3/4", 4: "4/4"})
        line_n(c, x0, y - 110, w, 8, dot=4, below={i: f"{i}/8" for i in range(9)}, size=10)
        c.setFont("Sans-Bold", 12)
        c.drawRightString(x0 - 20, y - 44, "Danica")
        c.drawRightString(x0 - 20, y - 114, "Vincent")
    else:
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN, y - 130, W - 2 * MARGIN, 120, 8)
        c.setStrokeColor(black)
        c.setFont("Sans", 10)
        c.drawString(MARGIN + 8, y - 24, "Draw your number line here.")
    y -= 160
    y = do_this(c, y, [("Same point on the number line → ", False), ("same amount", True), (".", False)])
    pick(c, y, "Who eats more pie?", [("A", "Danica eats more pie."), ("B", "They eat the same amount.")],
         [(None, "Danica eats more pie."), (None, "Vincent eats more pie."),
          (None, "Danica and Vincent eat the same amount."), (None, "Not enough information to compare.")],
         size2=18, size4=14)
    foot(c, 1)


def e2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Complete the fractions to make them ", False), ("true", True), (".", False)]],
              H("Complete the fractions to make true statements."))
    pairs = (((2, 1), (6, 3)), ((3, 2), (6, 4)), ((4, 3), (8, 6)))
    eqs = ([("1", "2"), " = ", ("", "6")], [("", "3"), " = ", ("4", "6")], [("3", "4"), " = ", ("6", "")])
    for k, ((n1, s1), (n2, s2)) in enumerate(pairs):
        x = MARGIN + 30 + k * 170
        vstrip(c, x, y - 6, 34, 150, n1, s1)
        vstrip(c, x + 60, y - 6, 34, 150, n2, s2)
        eq(c, x + 10, y - 200, eqs[k], size=22)
    y -= 250
    y = do_this(c, y, [("Count the ", False), ("shaded parts", True), (" and ", False), ("all the parts", True),
                       (" in each strip.", False)])
    if not S():
        note(c, y, "On the computer: type a number in each box.")
    foot(c, 2)


def e3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Which ", False), ("two equal fractions", True), (" can the point show?", False)]],
              H("Use the number line. Which two equivalent fractions can the point represent?"))
    if S():
        line_n(c, MARGIN + 70, y - 50, 380, 8, dot=6, above={0: "0/4", 2: "1/4", 4: "2/4", 6: "3/4", 8: "4/4"},
               below={i: f"{i}/8" for i in range(9)}, size=11)
    else:
        line_n(c, MARGIN + 70, y - 50, 380, 4, dot=3, below={0: "0", 4: "1"})
    y -= 110
    y = do_this(c, y, [("Fourths on top, eighths below. ", False), ("Same point = equal", True), (".", False)])
    pick(c, y, "Which two fractions?", [("A", "3/4 and 6/8"), ("B", "3/4 and 3/8")],
         [(None, "3/4 and 3/8"), (None, "4/5 and 8/10"), (None, "3/4 and 6/8"), (None, "3/4 and 1/4")])
    foot(c, 3)


def e4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Which fractions equal ", False), ("2 wholes", True), ("? Pick ", False), ("3", True), (".", False)]],
              H("Which fractions are equal to 2 wholes? Select the three correct answers."))
    y = do_this(c, y, [("2 wholes: the top number is ", False), ("2 times", True), (" the bottom number.", False)])
    if not S():
        note(c, y + 4, "On the computer, the choices are in this order, 1st–5th (check 3 boxes):")
        y -= 16
    items = ["4/2", "2/2", "2/1", "6/3", "1/2"]
    if S():
        items = [f"{f}   ({f.split('/')[1]} × 2 = {int(f.split('/')[1]) * 2})" for f in items]
    yes_no(c, y, "Circle yes or no.", [[(t, True)] for t in items])
    foot(c, 4)


def e5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("Use the strips. Which fraction equals ", False), ("1/3", True), ("?", False)]],
              H("The fraction strips shown can be used to find equivalent fractions.",
                "Which fraction is equivalent to 1/3?"))
    strip(c, MARGIN + 60, y - 6, 360, 36, 3, shaded=(0,) if S() else (), labels="unit" if S() else None)
    strip(c, MARGIN + 60, y - 48, 360, 36, 9, shaded=(0, 1, 2) if S() else (), labels="unit" if S() else None)
    y -= 110
    y = do_this(c, y, [("Line up 1/3 with the ninths. ", False), ("Count the ninths", True), (".", False)])
    pick(c, y, "Which fraction is equal to 1/3?", [("A", "1/9"), ("B", "3/9")],
         [(None, "3/9"), (None, "1/9"), (None, "3/3"), (None, "2/9")])
    foot(c, 5)


if __name__ == "__main__":
    for t, pages in (("A", [a1, a2, a3, a4, a5]), ("B", [b1, b2, b3, b4, b5]), ("C", [c1, c2, c3]),
                     ("D", [d1, d2, d3, d4, d5]), ("E", [e1, e2, e3, e4, e5])):
        build((f"Topic {t} Check", f"Module 5 Topic {t} Check:", f"G3_M5_Topic{t}_Check"), pages)
