"""Grade 3 Module 5 computer tests: Mid-Module Quiz (6) and End-of-Module Test (11).
COMPUTER HELPER (all choices listed 1st-4th in the computer's order) + SIMPLIFIED paper version (2 choices).

Run: python3 mod5_checks.py -> G3_M5_MidModule_Quiz_{Helper,Simplified}.pdf, G3_M5_EndOfModule_{Helper,Simplified}.pdf
"""
import math

from reportlab.lib.colors import black, white

from modified_test_kit import SOFT, choice_boxes
from test_builder import *  # noqa: F401,F403
from test_builder import T
from fraction_kit import SHADE, _poly, circle, eq, numline, rgrid, sfrac, strip, x_square  # after * import

T.unit, T.mod = "3 • 5", "Module 5"


def S():
    return T.simp


def H(*lines):
    """Helper question text: join, then wrap to short lines."""
    import textwrap
    return [[(ln, False)] for ln in textwrap.wrap(" ".join(lines), 54)]


def frame(c, x, y, text, size=None, bw=60):
    fill(c, x, y, text, size=size or (19 if S() else 16), bw=bw)


def brace(c, x0, x1, y, label):
    c.line(x0, y, x0, y - 6)
    c.line(x1, y, x1, y - 6)
    c.line(x0, y - 6, x1, y - 6)
    c.line((x0 + x1) / 2, y - 6, (x0 + x1) / 2, y - 12)
    c.setFont("Sans-Bold", 12)
    c.drawCentredString((x0 + x1) / 2, y - 26, label)


def tick_line(c, x, y, w, ticks, size=12):
    """Number line with ticks at positions 0..1 and stacked labels ('a/b')."""
    c.setLineWidth(1.6)
    c.line(x - 12, y, x + w + 12, y)
    for d in (-1, 1):
        ex = x - 12 if d < 0 else x + w + 12
        c.line(ex, y, ex - d * 7, y + 4)
        c.line(ex, y, ex - d * 7, y - 4)
    c.setLineWidth(1)
    for p, lab in ticks:
        px = x + p * w
        c.line(px, y - 7, px, y + 7)
        if lab:
            a, b = lab.split("/")
            sfrac(c, px, y - 22, a, b, size=size)


# ================================================================ MID-MODULE QUIZ

def q1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Natalie folded ", False), ("1", True), (" whole strip.", False)],
                        [("What unit fraction labels each part?", False)]],
              H("Natalie folded 1 whole fraction strip as pictured below.", "What unit fraction should Natalie use to label each part?"))
    strip(c, MARGIN + 40, y - 6, 400, 46, 8)
    if S():
        c.setFont("Sans", 11)
        for k in range(8):
            c.drawCentredString(MARGIN + 40 + 25 + k * 50, y - 68, str(k + 1))
    y -= 110
    y = do_this(c, y, [("Count the equal parts. ", False), ("Bottom number = parts.", True)])
    if S():
        frame(c, MARGIN + 20, y, "8 equal parts → each part is  1/___ .", bw=50)
        y -= 60
        choice_boxes(c, y, [("A", "1/8"), ("B", "1/6")], size=22, h=56, gap=18)
    else:
        frame(c, MARGIN + 20, y, "There are ___ equal parts.", bw=50)
        frame(c, MARGIN + 20, y - 40, "Natalie should label each part as  1/___ .", bw=50)
        rich_line(c, MARGIN, y - 90, [("On the computer: type the fraction in the box.", False)], 13)
    foot(c, 1)


def q2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Write the shaded part as a ", False), ("sum of unit fractions", True), (".", False)]],
              H("Enter the fraction of the circle that is shaded as a sum of unit fractions."))
    circle(c, MARGIN + 110, y - 90, 80, 6, shaded=(0, 1, 2, 3), start=100)
    if S():
        frames_x = MARGIN + 240
        frame(c, frames_x, y - 40, "6 equal parts.", bw=40)
        frame(c, frames_x, y - 80, "Each part is 1/6.", bw=40)
        frame(c, frames_x, y - 120, "___ parts are shaded.", bw=40)
    y -= 200
    y = do_this(c, y, [("Write ", False), ("1/6", True), (" for each shaded part. Add them.", False)])
    if S():
        eq(c, MARGIN + 30, y - 10, [("1", "6"), " + ", ("1", "6"), " + ", ("", "6"), " + ", ("", "6"), " = ", ("", "6")],
           size=22)
        y -= 80
        choice_boxes(c, y, [("A", "1/6 + 1/6 + 1/6 + 1/6 = 4/6"), ("B", "1/4 + 1/4 + 1/4 + 1/4 = 4/4")], size=20, h=56,
                     gap=18)
    else:
        eq(c, MARGIN + 30, y - 10, [("", ""), " + ", ("", ""), " + ", ("", ""), " + ", ("", ""), " = ", ("", "")], size=20)
        rich_line(c, MARGIN, y - 70, [("On the computer: type the sum in the box.", False)], 13)
    foot(c, 2)


def q3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Two sandwiches are the ", False), ("same size", True), (".", False)],
                        [("Brother says the triangles are ", False), ("bigger", True), (". Is he right?", False)]],
              H("Joni's dad makes 2 sandwiches that are the same size and cuts them two", "different ways. Joni's little brother wants triangles because he says the", "triangle parts are larger than the rectangle parts."))
    x_square(c, MARGIN + 80, y - 10, 120, shaded=(0,) if S() else ())
    strip(c, MARGIN + 280, y - 10, 120, 120, 4, shaded=(0,) if S() else ())
    if S():
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(MARGIN + 140, y - 150, "4 equal parts")
        c.drawCentredString(MARGIN + 340, y - 150, "4 equal parts")
    y -= 180
    y = do_this(c, y, [("Same whole + same number of parts = ", False), ("same size parts", True), (".", False)])
    if S():
        frame(c, MARGIN + 20, y, "Both are cut into  ___ .", bw=110)
        y -= 56
        choice_boxes(c, y, [("A", "He is incorrect. The parts are the same size."),
                            ("B", "He is correct. Triangles are bigger.")], size=17, h=56, gap=18)
    else:
        frame(c, MARGIN + 20, y, "Joni's brother is  ___ .", bw=110)
        frame(c, MARGIN + 20, y - 40, "Both wholes are cut into  ___ ,", bw=100)
        frame(c, MARGIN + 20, y - 80, "so the parts are the  ___  size.", bw=90)
        rich_line(c, MARGIN, y - 126, [("On the computer: two drop-down lists. Pick one answer from each.", False)], 13)
    foot(c, 3)


def q4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Two cakes are the ", False), ("same size", True), (".", False)],
                        [("Mr. Chu: ", False), ("1/4", True), ("    Mrs. Ramirez: ", False), ("1/6", True)],
                        [("Who has the larger piece?", False)]],
              H("A bakery had a chocolate cake and a vanilla cake that were the same size.", "Mr. Chu bought 1 fourth of the chocolate cake. Mrs. Ramirez bought", "1 sixth of the vanilla cake. Which best explains who bought a larger piece?"))
    strip(c, MARGIN + 110, y - 6, 300, 40, 4, shaded=(0,), labels="unit")
    strip(c, MARGIN + 110, y - 60, 300, 40, 6, shaded=(0,), labels="unit")
    c.setFont("Sans-Bold", 13)
    c.drawRightString(MARGIN + 100, y - 30, "Mr. Chu")
    c.drawRightString(MARGIN + 100, y - 84, "Mrs. Ramirez")
    y -= 126
    y = do_this(c, y, [("Fewer", True), (" equal parts → ", False), ("bigger", True), (" pieces.", False)])
    pick(c, y, "Who bought the larger piece?",
         [("A", "Mr. Chu.  1/4 > 1/6"), ("B", "Mrs. Ramirez.  1/6 > 1/4")],
         [(None, "Same size. Both have 1 as the numerator."),
          (None, "Mrs. Ramirez, 1/6 > 1/4. A cake with 6 pieces is bigger."),
          (None, "Mr. Chu, 1/4 > 1/6. Fourths have fewer parts, so each is bigger."),
          (None, "Mr. Chu, 1/6 > 1/4. Sixths have fewer parts, so each is bigger.")], size4=12.5, h4=34)
    foot(c, 4)


def tomato(c, x, y, r=13):
    c.setFillColor(SHADE)
    c.circle(x, y, r, stroke=1, fill=1)
    c.setFillColor(black)
    c.line(x, y + r, x, y + r + 5)


def q5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("8", True), (" tomatoes. Jack and ", False), ("3", True), (" friends share them equally.", False)],
                        [("What fraction does each person get?", False)]],
              H("The picture shows the tomatoes collected at the community garden.", "Jack and three of his friends equally shared the tomatoes.", "What fraction of the tomatoes did each person get?"))
    if S():
        for g in range(4):
            gx = MARGIN + 30 + g * 125
            c.setStrokeColor(SOFT)
            c.roundRect(gx, y - 70, 105, 64, 10)
            c.setStrokeColor(black)
            tomato(c, gx + 32, y - 40)
            tomato(c, gx + 72, y - 40)
            c.setFont("Sans", 11)
            c.drawCentredString(gx + 52, y - 86, ["Jack", "friend", "friend", "friend"][g])
        y -= 110
        frame(c, MARGIN + 20, y, "1 + 3 = 4 people.   8 ÷ 4 = ___ each.", bw=40)
        frame(c, MARGIN + 20, y - 40, "Each person gets  ___ / 8 .", bw=40)
        y -= 90
    else:
        for k in range(8):
            tomato(c, MARGIN + 40 + k * 40, y - 30)
        y -= 70
        y = do_this(c, y, [("Jack + 3 = ___ people.  8 ÷ ___ = ___ each", True)])
    pick(c, y, "What fraction did each person get?", [("A", "2/8"), ("B", "4/8")],
         [(None, "2/8"), (None, "3/8"), (None, "4/8"), (None, "2/1")])
    foot(c, 5)


def q6(c):
    y = start(c)
    y = qtext(c, y, 6, [[("Match each fraction to its picture.", False)]],
              H("Match each fraction with the image that represents it.", "Move one fraction into each box."))
    rich_line(c, MARGIN, y, [("Fractions:     ", True), ("1/3        1/2        3/4", False)], 20 if S() else 17)
    y -= 50
    for k, (n, sh, hint) in enumerate(((2, (1,), "2 parts, 1 shaded"), (3, (0,), "3 parts, 1 shaded"),
                                       (4, (0, 1, 2), "4 parts, 3 shaded"))):
        yy = y - k * 120
        rich_line(c, MARGIN, yy - 26, [(f"Box {k + 1}", True)], 15)
        strip(c, MARGIN + 80, yy - 4, 240, 40, n, shaded=sh)
        if S():
            c.setFont("Sans", 12)
            c.drawString(MARGIN + 80, yy - 62, hint)
        sfrac(c, MARGIN + 400, yy - 24, "", "", size=22)
    rich_line(c, MARGIN, y - 370, [("Top number = shaded parts.  Bottom number = all the parts.", True)], 14)
    foot(c, 6)


# ================================================================ END-OF-MODULE TEST

def e1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("7", True), (" hooks, equally spaced. Where is each hook?", False)]],
              H("Hugo put 7 equally spaced hooks on a wire. The whole length is from the", "first hook to the last hook. Which number line shows where each hook is?"))
    if S():
        for k in range(7):
            hx = MARGIN + 60 + k * 60
            c.circle(hx, y - 20, 5, fill=1)
        c.line(MARGIN + 60, y - 20, MARGIN + 420, y - 20)
        for k in range(6):
            c.setFont("Sans", 11)
            c.drawCentredString(MARGIN + 90 + k * 60, y - 38, f"space {k + 1}")
        y -= 64
        y = do_this(c, y, [("7 hooks make ", False), ("6", True), (" equal spaces → ", False), ("sixths", True), (".", False)])
        opts = [("A", [(k / 6, f"{k}/6") for k in range(7)]),
                ("B", [(k / 7, f"{k}/7") for k in range(8)])]
    else:
        y = do_this(c, y, [("Count the ", False), ("spaces", True), (" between hooks, not the hooks.", False)])
        rich_line(c, MARGIN, y, [("On the computer, the choices are in this order:", False)], 13)
        y -= 20
        un6 = [0, 1 / 3 * 0.75, 2 / 3 * 0.8, 0.65, 0.76, 0.88, 1]
        un7 = [0, 0.08, 0.17, 0.27, 0.47, 0.56, 0.74, 1]
        opts = [("1st", [(k / 6, f"{k}/6") for k in range(7)]),
                ("2nd", list(zip(un6, ["0/6", "1/3", "2/3", "3/3", "4/6", "5/6", "6/6"]))),
                ("3rd", [(k / 7, f"{k}/7") for k in range(8)]),
                ("4th", list(zip(un7, [f"{k}/7" for k in range(8)])))]
    h = 84 if S() else 70
    for k, (lab, ticks) in enumerate(opts):
        top = y - k * (h + 12)
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN + 10, top - h, W - 2 * MARGIN - 20, h, 8)
        c.setStrokeColor(black)
        c.setFont("Sans-Bold", 13)
        c.drawString(MARGIN + 22, top - h / 2 - 4, lab)
        tick_line(c, MARGIN + 90, top - 22, 380, ticks)
    foot(c, 1)


def e2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Compare Strip A and Strip B. Each is ", False), ("1", True), (" whole.", False)]],
              H("Talia compares the strip diagrams. Each is shaded to show a fraction", "of 1 whole. Which statement about the fractions is true?"))
    for k, (lab, n, sh) in enumerate((("Strip A", 3, (0, 1)), ("Strip B", 6, (0, 1, 2, 3)))):
        yy = y - 10 - k * 90
        c.setFont("Sans-Bold", 13)
        c.drawRightString(MARGIN + 90, yy - 22, lab)
        strip(c, MARGIN + 100, yy, 300, 34, n, shaded=sh)
        brace(c, MARGIN + 100, MARGIN + 400, yy - 40, "1 whole")
        if S():
            c.setFont("Sans", 12)
            c.drawString(MARGIN + 415, yy - 22, "2/3" if k == 0 else "4/6")
    y -= 200
    if S():
        c.setStrokeColor(SOFT)
        c.setDash(4, 3)
        c.line(MARGIN + 300, y + 200 - 4, MARGIN + 300, y + 200 - 130)
        c.setDash()
        c.setStrokeColor(black)
        y = do_this(c, y, [("Same whole. Does the shading end in the ", False), ("same place", True), ("?", False)])
    pick(c, y, "Which statement is true?",
         [("A", "Equivalent. The shaded parts are the same size."), ("B", "Not equivalent. A has 3 parts and B has 6.")],
         [(None, "Not equivalent, because A has 3 parts and B has 6 parts in all."),
          (None, "Equivalent, because the shaded area of A is the same size as B's."),
          (None, "Not equivalent, because A has only 2 shaded parts and B has 4."),
          (None, "Equivalent, because B's shaded area is greater than its unshaded area.")], size4=12, h4=34, size2=16)
    foot(c, 2)


def e3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Same size granola bars.", False)],
                        [("Jerry ate ", False), ("3/6", True), (".   His son ate ", False), ("3/8", True), (".", False)],
                        [("Who ate more?", False)]],
              H("Jerry and his son have the exact same granola bars. Jerry has eaten 3/6", "of his bar. His son has eaten 3/8 of his own bar. Who has eaten more?"))
    for k, (lab, n) in enumerate((("Jerry", 6), ("Son", 8))):
        yy = y - 6 - k * 60
        c.setFont("Sans-Bold", 13)
        c.drawRightString(MARGIN + 90, yy - 22, lab)
        strip(c, MARGIN + 100, yy, 320, 36, n, shaded=(0, 1, 2), labels="unit" if S() else None)
    y -= 140
    y = do_this(c, y, [("Both ate ", False), ("3", True), (" pieces. Whose pieces are ", False), ("bigger", True), ("?", False)])
    pick(c, y, "Who has eaten more?",
         [("A", "Jerry. His pieces are bigger."), ("B", "His son. He has 8 pieces.")],
         [(None, "The same amount, because both ate 3 pieces."),
          (None, "Jerry, because his pieces are bigger and they both ate 3 pieces."),
          (None, "Jerry, because his pieces are smaller and they both ate 3 pieces."),
          (None, "The son, because he has 8 pieces and Jerry has only 6.")], size4=12.5, h4=34, size2=18)
    foot(c, 3)


def e4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Compare ", False), ("3/8", True), (" and ", False), ("5/8", True), (" on the number line.", False)]],
              H("Daniel draws a number line to compare 3/8 and 5/8.", "Which statement about the fractions is true?"))
    numline(c, MARGIN + 50, y - 30, 400, 8, {k: f"{k}/8" for k in range(1, 8)} if S() else {3: "3/8", 5: "5/8"})
    if S():
        for k, col in ((3, SHADE),):
            pass
        c.setFillColor(SHADE)
        c.circle(MARGIN + 50 + 3 * 50, y - 30, 6, fill=1)
        c.circle(MARGIN + 50 + 5 * 50, y - 30, 6, fill=1)
        c.setFillColor(black)
    y -= 90
    y = do_this(c, y, [("Closer to ", False), ("0", True), (" → smaller.  Farther from 0 → ", False), ("bigger", True), (".", False)])
    pick(c, y, "Which statement is true?",
         [("A", "3/8 < 5/8.  3/8 is closer to 0."), ("B", "3/8 > 5/8.  3/8 is farther from 0.")],
         [(None, "3/8 = 5/8, because they are the same distance from zero."),
          (None, "3/8 > 5/8, because 3/8 is a greater distance from zero than 5/8."),
          (None, "3/8 < 5/8, because 3/8 is closer to zero on the number line than 5/8."),
          (None, "5/8 < 3/8, because 5/8 is closer to zero on the number line than 3/8.")], size4=12, h4=34, size2=19)
    foot(c, 4)


def e5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("Which fractions are ", False), ("equal", True), (" to the shaded part?", False)]],
              H("Which fractions are equivalent to the shaded portion of the model?"))
    x0 = MARGIN + 80
    rgrid(c, x0, y - 6, 4, 2, 50, cw=70, shaded=(0, 3, 5, 6))
    brace(c, x0, x0 + 280, y - 112, "1")
    y -= 170
    if S():
        frame(c, MARGIN + 20, y, "8 equal parts.  ___ are shaded.  That is  ___ / 8 .", bw=40)
        frame(c, MARGIN + 20, y - 38, "4 out of 8 is  half  the model.", bw=40)
        y -= 80
    else:
        y = do_this(c, y, [("Count: ___ shaded out of ___ parts. Is that half?", True)])
    pick(c, y, "Which fractions are equivalent?", [("A", "1/2 and 2/4"), ("B", "3/8 and 5/8")],
         [(None, "2/4 and 4/4"), (None, "2/4 and 2/8"), (None, "1/2 and 2/4"), (None, "2/8 and 5/8")])
    foot(c, 5)


def e6(c):
    y = start(c)
    y = qtext(c, y, 6, [[("What fraction is point ", False), ("R", True), ("?", False)]],
              H("At what fraction is point R on the number line?"))
    numline(c, MARGIN + 60, y - 40, 380, 4, {1: "1/4", 2: "2/4"} if S() else {})
    c.circle(MARGIN + 60 + 3 * 95, y - 40, 5, fill=1)
    c.setFont("Sans-Bold", 15)
    c.drawCentredString(MARGIN + 60 + 3 * 95, y - 22, "R")
    y -= 100
    y = do_this(c, y, [("Count the jumps from 0 to 1: ", False), ("4", True), (".   Count jumps to R.", False)])
    if S():
        frame(c, MARGIN + 20, y, "R is ___ jumps out of 4.", bw=40)
        y -= 50
    pick(c, y, "Where is point R?", [("A", "3/4"), ("B", "1/4")],
         [(None, "3/3"), (None, "1/4"), (None, "3/4"), (None, "4/6")])
    foot(c, 6)


def e7(c):
    y = start(c)
    y = qtext(c, y, 7, [[("Roy ate the ", False), ("shaded", True), (" part of the pie.", False)]],
              H("Roy baked a small pecan pie. The shaded part of the model is the part", "of the pie Roy ate. Which statement is true?"))
    circle(c, MARGIN + 110, y - 70, 64, 3, shaded=(0,), start=90)
    if S():
        frame(c, MARGIN + 220, y - 50, "___ equal parts", bw=40)
        frame(c, MARGIN + 220, y - 90, "He ate ___ part.", bw=40)
    y -= 160
    pick(c, y, "Which statement is true?",
         [("A", "Roy ate 1/3. 3 equal parts, he ate 1."), ("B", "Roy ate 1/2. He ate 1 and 2 were left.")],
         [(None, "Roy ate 1/2, because he ate 1 part and had 2 parts left over."),
          (None, "Roy ate 1/3, because there are 3 equal parts and he ate 1 of them."),
          (None, "Roy ate 2/1, because he ate 1 part and had 2 parts left over."),
          (None, "Roy ate 3/1, because there are 3 equal parts and he ate 1 of them.")], size4=12.5, h4=34, size2=18)
    foot(c, 7)


def plant(c, x, y, bug):
    c.setLineWidth(2)
    c.line(x, y, x, y + 60)
    c.setLineWidth(1)
    for k in range(4):
        c.ellipse(x - 9, y + 22 + k * 10, x, y + 28 + k * 10)
        c.ellipse(x, y + 22 + k * 10, x + 9, y + 28 + k * 10)
    if bug:
        c.setFillColor(SHADE)
        for d in (-1, 1):
            _poly(c, [(x, y + 72), (x + d * 13, y + 82), (x + d * 11, y + 64)], SHADE, lw=1)
        c.setFillColor(black)


def e8(c):
    y = start(c)
    y = qtext(c, y, 8, [[("8", True), (" plants. Butterflies are on some of them.", False)],
                        [("Which equation shows the plants with butterflies?", False)]],
              H("The picture shows 8 milkweed plants. Monarch butterflies are feeding", "on some of them. Which equation shows the fraction with butterflies?"))
    bugs = (1, 3, 4, 5, 7)
    for k in range(8):
        px = MARGIN + 50 + k * 56
        plant(c, px, y - 100, k in bugs)
        if S():
            c.setFont("Sans", 11)
            c.drawCentredString(px, y - 116, str(k + 1))
    y -= 140
    if S():
        frame(c, MARGIN + 20, y, "___ of 8 plants have butterflies.  Each plant is 1/8.", bw=40)
        y -= 46
    else:
        y = do_this(c, y, [("Each plant is ", False), ("1/8", True), (". Count the plants with butterflies.", False)])
    pick(c, y, "Which equation is correct?",
         [("A", "1/8 + 1/8 + 1/8 + 1/8 + 1/8 = 5/8"), ("B", "1/5 + 1/5 + 1/5 + 1/5 + 1/5 = 5/5")],
         [(None, "1/8 + 1/8 + 1/8 + 1/8 + 1/8 = 5/8"), (None, "1/8 + 1/8 + 1/8 = 3/8"),
          (None, "1/5 + 1/5 + 1/5 + 1/5 + 1/5 = 5/5"), (None, "1/5 + 1/5 + 1/5 = 3/5")], size2=18)
    foot(c, 8)


def pepper(c, x, y):
    p = c.beginPath()
    p.moveTo(x, y)
    p.curveTo(x - 12, y - 20, x - 8, y - 50, x + 2, y - 62)
    p.curveTo(x + 10, y - 50, x + 12, y - 20, x, y)
    c.drawPath(p, stroke=1, fill=0)
    c.line(x, y, x + 3, y + 8)


def e9(c):
    y = start(c)
    y = qtext(c, y, 9, [[("Austin and Farah share ", False), ("6", True), (" peppers equally.", False)],
                        [("What fraction does each person get?", False)]],
              H("Austin and Farah equally shared a tray of jalapeño peppers.", "What fraction of the peppers did each person get?"))
    c.setStrokeColor(SOFT if not S() else black)
    c.roundRect(MARGIN + 40, y - 96, 360, 86, 12)
    c.setStrokeColor(black)
    for k in range(6):
        pepper(c, MARGIN + 75 + k * 58, y - 22)
    if S():
        c.setDash(4, 3)
        c.line(MARGIN + 220, y - 6, MARGIN + 220, y - 100)
        c.setDash()
        c.setFont("Sans-Bold", 13)
        c.drawCentredString(MARGIN + 130, y - 116, "Austin")
        c.drawCentredString(MARGIN + 310, y - 116, "Farah")
    y -= 150
    if S():
        frame(c, MARGIN + 20, y, "2 people → 2 equal parts.  Each gets  1/___ .", bw=40)
        y -= 50
        choice_boxes(c, y, [("A", "1/2"), ("B", "1/6")], size=22, h=56, gap=18)
    else:
        y = do_this(c, y, [("2 people share", False), (" → 2 equal parts.", True)])
        frame(c, MARGIN + 20, y, "Each person got  ___  of the peppers.", bw=60)
        rich_line(c, MARGIN, y - 46, [("On the computer: type the fraction in the box.", False)], 13)
    foot(c, 9)


def fig_pair(kind):
    def draw(c, x, ymid):
        s = 44
        if kind == 0:
            circle(c, x + 26, ymid, 22, 4, shaded=(2,))
            circle(c, x + 80, ymid, 22, 1)
            for f in (-0.5, 0, 0.5):
                c.line(x + 80 + f * 22, ymid - 22 * math.cos(math.asin(abs(f))), x + 80 + f * 22,
                       ymid + 22 * math.cos(math.asin(abs(f))))
        elif kind == 1:
            circle(c, x + 26, ymid, 24, 3, shaded=(1,))
            circle(c, x + 82, ymid, 15, 3, shaded=(1,))
        elif kind == 2:
            strip(c, x + 4, ymid + s / 2, s, s, 3, shaded=(0,), widths=[0.5, 0.25, 0.25])
            c.setFillColor(white)
            c.rect(x + 60, ymid - s / 2, s, s, fill=1)
            c.setFillColor(SHADE)
            c.rect(x + 60, ymid - s / 2, s, s / 2, fill=1)
            c.setFillColor(black)
            c.line(x + 60, ymid + s / 4, x + 60 + s, ymid + s / 4)
        else:
            rgrid(c, x + 4, ymid + s / 2, 1, 3, s / 3, cw=s * 0.7, shaded=(0,))
            strip(c, x + 60, ymid + s / 2, s * 0.7, s, 3, shaded=(2,))
    return draw


def e10(c):
    y = start(c)
    y = qtext(c, y, 10, [[("Two ", False), ("same-size", True), (" shapes. ", False), ("1/3", True),
                          (" of each is shaded.", False)], [("Which pair could it be?", False)]],
              H("Meredith drew two same-sized figures and then shaded 1/3 of each figure.", "Which set of figures could be the ones that Meredith drew and shaded?"))
    y = do_this(c, y, [("Check: same size? ", False), ("3 equal parts", True), ("? 1 shaded?", False)])
    if S():
        rich_line(c, MARGIN, y, [("Circle the correct letter.", True)], 17)
        items, kinds = [("A", "Same size, 3 equal parts, 1 shaded"), ("B", "Different sizes")], [3, 1]
        h = 80
    else:
        rich_line(c, MARGIN, y, [("On the computer, the choices are in this order:", False)], 13)
        items = [("1st", "Two circles"), ("2nd", "Big circle + small circle"), ("3rd", "Two rectangles"),
                 ("4th", "Two rectangles")]
        kinds = [0, 1, 2, 3]
        h = 66
    choice_boxes(c, y - 20, items, size=15, h=h, gap=12, pics=[fig_pair(k) for k in kinds])
    foot(c, 10)


def e11(c):
    y = start(c)
    y = qtext(c, y, 11, [[("The market is ", False), ("1/4", True), (" of the way", False)],
                         [("from home to the library. Which point is it?", False)]],
              H("Tara walks from home to the library. On the way, she stops at a market", "that is 1/4 of the way to the library. Which point is the market?"))
    x0, w = MARGIN + 70, 380
    numline(c, x0, y - 50, w, 4, {})
    c.setFillColor(white)
    c.rect(x0 + w - 12, y - 84, 30, 26, stroke=0, fill=1)
    c.setFillColor(black)
    for k, lab in enumerate(("F", "G", "H", "J")):
        c.setFont("Sans-Bold", 16)
        c.drawCentredString(x0 + (k + 1) * w / 4, y - 32, lab)
        if S():
            sfrac(c, x0 + (k + 1) * w / 4, y - 72, str(k + 1), "4", size=12)
    c.setFont("Sans-Bold", 12)
    c.drawCentredString(x0, y - 100, "Home")
    c.drawCentredString(x0 + w + 30, y - 100, "Library")
    y -= 130
    y = do_this(c, y, [("1/4", True), (" = the ", False), ("first", True), (" jump from home.", False)])
    pick(c, y, "Which point is the market?", [("A", "Point F"), ("B", "Point H")],
         [(None, "Point F"), (None, "Point G"), (None, "Point H"), (None, "Point J")])
    foot(c, 11)


if __name__ == "__main__":
    build(("Mid-Module Quiz", "Module 5 Mid-Module Quiz:", "G3_M5_MidModule_Quiz"), [q1, q2, q3, q4, q5, q6])
    build(("End-of-Module Test", "Module 5 End-of-Module Test:", "G3_M5_EndOfModule"),
          [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11])
