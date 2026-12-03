"""Grade 3 Module 4 tests: Topic A + Topic B TEKS Progress Checks (COMPUTER HELPER + SIMPLIFIED)
and the End-of-Module Assessment (paper HELPER with the book's letters + SIMPLIFIED).

Run: python3 mod4_checks.py
  -> G3_M4_TopicA_Check_{Helper,Simplified}.pdf, G3_M4_TopicB_Check_{Helper,Simplified}.pdf,
     G3_M4_EndOfModule_{Helper,Simplified}.pdf
"""
from area_kit import DARK_TILE, TILE, box, count_marks, dashed, dims, grid, partial, poly
from test_builder import *  # noqa: F401,F403
from test_builder import T
from modified_test_kit import choice_boxes

T.unit, T.mod = "3 • 4", "Module 4"


def area_line(c, y, text, size=18, x=MARGIN + 30, bw=50):
    fill(c, x, y, text, size=size, bw=bw)
    return y - 38


def pick_letters(c, y, ask_line, two, four, **kw):
    """Paper test: the helper keeps the book's letters."""
    return pick(c, y, ask_line, two, four, **kw)


# ================================================================ TOPIC A

def a1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("36", True), (" tiles.  ", False), ("4", True), (" equal rows.", False)],
                        [("How many tiles in each row?", False)]],
              [[("Amy makes a rectangle with ", False), ("36", True), (" square inch tiles.", False)],
               [("The tiles are in ", False), ("4", True), (" equal rows.", False)],
               [("How many tiles are in each row?", False)]])
    if T.simp:
        cell = 26
        x = MARGIN + 70
        grid(c, x, y - 6, 9, 4, cell, fill=TILE)
        for j in range(4):
            rich_line(c, MARGIN, y - 6 - j * cell - 18, [(f"row {j + 1}", True)], 12)
        rich_line(c, x + 9 * cell + 14, y - 58, [("36 tiles", True)], 16)
        y -= 6 + 4 * cell + 30
        y = do_this(c, y, [("Count the tiles in ", False), ("1", True), (" row.   36 ÷ 4 = ___", True)])
    else:
        y = strips(c, MARGIN, y, [(f"row {k}", ["?"], "none") for k in range(1, 5)], 200, h=28, size=15,
                   total="36 tiles in all", label_w=70) + 10
        y = do_this(c, y, [("Divide:  ", False), ("36 ÷ 4 = ___", True), ("   (Think: 4 × ___ = 36)", False)])
    pick(c, y, "How many tiles in each row?", [("A", "9"), ("B", "144")],
         [(None, "9"), (None, "32"), (None, "40"), (None, "144")])
    foot(c, 1)


def kitchen(c, x, y, cell, labels):
    cols, rows = 7, 9
    grid(c, x, y, cols, rows, cell)
    c.setFillColor(DARK_TILE)
    c.setLineWidth(2)
    c.rect(x + cell * 0.8, y - rows * cell + cell * 0.6, cols * cell - 1.6 * cell, rows * cell - 1.5 * cell,
           stroke=1, fill=1)
    c.setLineWidth(1)
    c.setFillColor(black)
    c.setFont("Sans-Bold", 14)
    c.drawCentredString(x + cols * cell / 2, y - rows * cell / 2, "rug")
    if labels:
        count_marks(c, x, y, cols, rows, cell, size=10)
        dims(c, x, y, cols * cell, rows * cell, right="9 rows", size=14)
        rich_line(c, x, y + 20, [("7 in each row", True)], 14)
    return y - rows * cell


def a2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Find the area of the ", False), ("whole", True), (" floor.", False)],
                        [("Count the tiles under the rug too.", False)]],
              [[("Gina's kitchen floor has square foot tiles.", False)],
               [("A rug is on top. What is the area of the floor,", False)],
               [("including the part under the rug?", False)]])
    y = kitchen(c, MARGIN + 140, y - 26, 24 if T.simp else 19, T.simp)
    y = do_this(c, y - (26 if T.simp else 16), [("9 rows × 7 = ___" if T.simp else "___ rows × ___ in each row = ___", True)])
    pick(c, y, "What is the area of the floor?", [("A", "63 square feet"), ("B", "16 square feet")],
         [(None, "16 square feet"), (None, "32 square feet"), (None, "63 square feet"), (None, "70 square feet")],
         h4=32, size4=14)
    foot(c, 2)


RUGS = [("A", 1, 1, 6, 3), ("B", 1, 5, 6, 2), ("C", 8, 1, 3, 5), ("D", 13, 1, 4, 4)]


def a3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Find the area of each rug.", False)]],
              [[("A store manager measures the rugs.", False)],
               [("Each □ is 1 square unit. What is the area of each rug?", False)]])
    cell = 26
    x = MARGIN + 16
    top = y - 6
    grid(c, x, top, 18, 8, cell)
    for name, c0, r0, w, h in RUGS:
        rx, ry = x + c0 * cell, top - r0 * cell
        if T.simp:
            grid(c, rx, ry, w, h, cell, fill=TILE, lw=1)
            c.setLineWidth(2.5)
            c.rect(rx, ry - h * cell, w * cell, h * cell)
            c.setLineWidth(1)
            c.setFillColor(white)
            c.rect(rx + w * cell / 2 - 11, ry - h * cell / 2 - 9, 22, 20, stroke=0, fill=1)
            c.setFillColor(black)
            c.setFont("Sans-Bold", 14)
            c.drawCentredString(rx + w * cell / 2, ry - h * cell / 2 - 5, name)
        else:
            box(c, rx, ry, w * cell, h * cell, name, size=14)
    y = top - 8 * cell - 30
    rich_line(c, MARGIN, y, [("Number bank:   ", True), ("12    15    16    18" if T.simp else "12    14    15    16    18    20",
                                                          False)], 17)
    y -= 40
    rows = (["Rug A:   6 × 3 = ___", "Rug B:   6 × 2 = ___", "Rug C:   3 × 5 = ___", "Rug D:   4 × 4 = ___"] if T.simp
            else ["Rug A:   ___ × ___ = ___", "Rug B:   ___ × ___ = ___", "Rug C:   ___ × ___ = ___",
                  "Rug D:   ___ × ___ = ___"])
    if not T.simp:
        rich_line(c, MARGIN, y, [("On the computer, move one number into each box.", False)], 13)
        y -= 34
    lines(c, MARGIN + 30, y, [r + "  square units" for r in rows], size=18, gap=40)
    foot(c, 3)


OPTS24 = [(7, 3), (6, 4), (7, 4), (8, 3), (6, 6)]


def a4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Which rectangles have an area of ", False), ("24", True), ("?", False)]],
              [[("Some squares are placed. Each square is 1 square inch.", False)],
               [("Which rectangles have an area of ", False), ("24", True), (" square inches?", False)],
               [("Select the ", False), ("two", True), (" correct answers.", False)]])
    opts = [(6, 4), (7, 3), (8, 3)] if T.simp else OPTS24
    cell = 22 if T.simp else 14
    gap = 26 if T.simp else 8
    y -= 4
    for k, (cols, rows) in enumerate(opts):
        hgt = rows * cell
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN + 10, y - hgt - 14, W - 2 * MARGIN - 20, hgt + 22, 8)
        c.setStrokeColor(black)
        label = "ABC"[k] if T.simp else ORD5[k]
        c.setFont("Sans-Bold", 15)
        c.drawString(MARGIN + 20, y - hgt / 2 - 5, label)
        partial(c, MARGIN + 60, y - 2, cols, rows, cell, fill=TILE)
        tx = MARGIN + 60 + 8 * cell + 30
        if T.simp:
            fill(c, tx, y - hgt / 2 - 6, f"{rows} × {cols} = ___", size=19, bw=46)
            rich_line(c, W - MARGIN - 110, y - hgt / 2 - 6, [("yes    no", True)], 17)
        else:
            fill(c, tx, y - hgt / 2 - 6, "___ × ___ = ___", size=16, bw=36)
            rich_line(c, W - MARGIN - 90, y - hgt / 2 - 6, [("yes   no", True)], 15)
        y -= hgt + 22 + gap
    rich_line(c, MARGIN, y + 4, [("Circle ", False), ("yes", True), (" when the answer is 24.", False)]
              + ([("  Two are yes.", True)] if not T.simp else []), 15)
    foot(c, 4)


ORD5 = ["1st", "2nd", "3rd", "4th", "5th"]


# ================================================================ TOPIC B

def b1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Push the rectangles together.", False)], [("What is the ", False), ("total", True),
                                                                      (" area?", False)]],
              [[("Ahmed makes the two rectangles with square tiles.", False)],
               [("He pushes them together to make one longer rectangle.", False)],
               [("What is the area of the new, longer rectangle?", False)]])
    cell = 22
    x = MARGIN + 20
    grid(c, x, y - 20, 9, 4, cell, fill=TILE if T.simp else None)
    grid(c, x + 9 * cell + 40, y - 20, 6, 4, cell, fill=TILE if T.simp else None)
    if T.simp:
        dims(c, x, y - 20, 9 * cell, 4 * cell, top="9", side="4", size=14)
        dims(c, x + 9 * cell + 40, y - 20, 6 * cell, 4 * cell, top="6", size=14)
        rich_line(c, x + 15 * cell + 60, y - 70, [("4 rows", True)], 14)
    y -= 20 + 4 * cell + 30
    y = lines(c, MARGIN + 20, y, ["4 × 9 = 36        4 × 6 = 24", "36 + 24 = ___"] if T.simp else
              ["___ × ___ = ___      ___ × ___ = ___"], size=18, gap=36)
    y = do_this(c, y, [("Add the two areas.", False)] if T.simp else [("Find each area. Then ", False), ("add", True), (".", False)])
    pick(c, y, "What is the area of the long rectangle?", [("A", "60 square units"), ("B", "24 square units")],
         [(None, "24 square units"), (None, "36 square units"), (None, "38 square units"), (None, "60 square units")])
    foot(c, 1)


def b2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("What is the ", False), ("total", True), (" area?", False)]],
              [[("The large rectangle is made of two smaller rectangles,", False)],
               [("one shaded and one unshaded. What is the total area?", False)]])
    cell = 22 if T.simp else 18
    x = MARGIN + 150
    top = y - 24
    grid(c, x, top, 8, 5, cell, fill=TILE)
    grid(c, x, top - 5 * cell, 8, 3, cell)
    c.setLineWidth(2)
    c.rect(x, top - 8 * cell, 8 * cell, 8 * cell)
    c.setLineWidth(1)
    dims(c, x, top, 8 * cell, 5 * cell, top="8 units", side="5 units", size=14)
    dims(c, x, top - 5 * cell, 8 * cell, 3 * cell, side="3 units", size=14)
    y = top - 8 * cell - 30
    y = lines(c, MARGIN + 20, y, ["5 × 8 = 40      3 × 8 = 24", "40 + 24 = ___"] if T.simp else
              ["Shaded:  ___ × 8 = ___     White:  ___ × 8 = ___", "___ + ___ = ___"], size=15, gap=32)
    y = do_this(c, y, [("Add", True), (" the shaded part and the white part.", False)])
    pick(c, y, "What is the total area?", [("A", "64 square units"), ("B", "40 square units")],
         [(None, "64 square units"), (None, "40 square units"), (None, "32 square units"), (None, "24 square units")],
         h4=30, size4=14)
    foot(c, 2)


def b3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Hallway: ", False), ("4", True), (" by ", False), ("10", True), (" feet.  Rug: ", False),
                         ("2", True), (" by ", False), ("8", True), (" feet.", False)],
                        [("What area is ", False), ("not", True), (" covered by the rug?", False)]],
              [[("Miss Diaz's hallway floor is ", False), ("4", True), (" feet wide and ", False), ("10", True),
                (" feet long.", False)],
               [("Her rug is ", False), ("2", True), (" feet wide and ", False), ("8", True), (" feet long.", False)],
               [("What is the area of the floor ", False), ("not", True), (" covered by the rug?", False)]])
    u = 30 if T.simp else 20
    x = MARGIN + 110
    top = y - 24
    box(c, x, top, 10 * u, 4 * u, fill=DARK_TILE if not T.simp else TILE)
    box(c, x + u, top - u, 8 * u, 2 * u, "rug", size=14)
    dims(c, x, top, 10 * u, 4 * u, bottom="10 feet", right="4 feet", size=14)
    c.setFont("Sans-Bold", 13)
    c.drawCentredString(x + 5 * u, top - u + 4, "8 feet")
    c.drawString(x + u + 6, top - 2 * u - 4, "2 feet")
    y = top - 4 * u - 50
    y = lines(c, MARGIN + 20, y, ["Hallway:  4 × 10 = 40      Rug:  2 × 8 = 16", "40 − 16 = ___"] if T.simp else
              ["Hallway:  ___ × ___ = ___", "Rug:  ___ × ___ = ___", "___ − ___ = ___"], size=15, gap=28)
    y = do_this(c, y, [("Whole floor ", False), ("minus", True), (" the rug.", False)])
    pick(c, y, "What area is not covered?", [("A", "24 square feet"), ("B", "40 square feet")],
         [(None, "8 square feet"), (None, "16 square feet"), (None, "24 square feet"), (None, "40 square feet")],
         h4=30, size4=14)
    foot(c, 3)


def l_shape(c, x, y, u, simp):
    """5 in wide x 11 in tall, plus 4 in more to the right on the bottom 4 in.  (x, y) = bottom-left."""
    poly(c, [(0, 0), (9, 0), (9, 4), (5, 4), (5, 11), (0, 11)], x, y, u)
    dashed(c, x, y + 4 * u, x + 5 * u, y + 4 * u)
    c.setFont("Sans-Bold", 13)
    c.drawCentredString(x + 2.5 * u, y + 11 * u + 6, "5 in")
    c.drawCentredString(x + 7 * u, y + 4 * u + 6, "4 in")
    c.drawRightString(x - 6, y + 5.5 * u, "11 in")
    c.drawString(x + 9 * u + 6, y + 2 * u - 4, "4 in")
    if simp:
        c.setFillColor(HexColor("#555555"))
        c.drawCentredString(x + 4.5 * u, y - 16, "9 in")
        c.drawString(x + 5 * u + 6, y + 7.5 * u, "7 in")
        c.setFillColor(black)
        c.setFont("Sans-Bold", 15)
        c.drawCentredString(x + 2.5 * u, y + 7.5 * u - 5, "5 × 7")
        c.drawCentredString(x + 4.5 * u, y + 2 * u - 5, "9 × 4")


def b4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Find the area of the shaded shape.", False)]],
              [[("The figure is made up of rectangles.", False)],
               [("What is the area of the shaded figure?", False)]])
    u = 17
    l_shape(c, MARGIN + 60, y - 30 - 11 * u, u, T.simp)
    x = MARGIN + 60 + 9 * u + 50
    yy = y - 50
    rows = (["Top:   5 × 7 = 35", "Bottom:   9 × 4 = 36", "35 + 36 = ___"] if T.simp else
            ["Top:  ___ × ___ = ___", "Bottom:  ___ × ___ = ___", "___ + ___ = ___"])
    lines(c, x, yy, rows, size=15, gap=38)
    if not T.simp:
        rich_line(c, x, yy - 130, [("Hint: top part is 11 − 4 = ", False), ("7", True), (" in tall.", False)], 12)
        rich_line(c, x, yy - 150, [("Bottom part is 5 + 4 = ", False), ("9", True), (" in long.", False)], 12)
    y = do_this(c, y - 30 - 11 * u - 40, [("Split", True), (" at the dashed line. Then ", False), ("add", True), (".", False)])
    pick(c, y, "What is the area of the shaded figure?", [("A", "71 square inches"), ("B", "99 square inches")],
         [(None, "99 square inches"), (None, "71 square inches"), (None, "55 square inches"), (None, "24 square inches")])
    foot(c, 4)


# ================================================================ END OF MODULE (paper)

def e1(c):
    y = start(c)
    y = qtext(c, y, 1, [[("Which array measures the area the right way?", False)]],
              [[("Jasmine and Roland tile a piece of paper with unit squares.", False)],
               [("Can one of the arrays correctly measure the area?", False)],
               [("If so, which array? Explain why.", False)]])
    cell = 30
    x1, x2 = MARGIN + 30, MARGIN + 290
    rich_line(c, x1, y - 6, [("Jasmine's Array", True)], 14)
    rich_line(c, x2, y - 6, [("Roland's Array", True)], 14)
    grid(c, x1, y - 16, 6, 4, cell, lw=2)
    for i in range(6):
        for j in range(4):
            c.setLineWidth(1.5)
            c.rect(x2 + i * (cell + 3) + 2, y - 16 - j * (cell + 3) - cell - 2, cell - 2, cell - 2)
    c.setLineWidth(1)
    y -= 16 + 4 * (cell + 3) + 30
    y -= 10
    if T.simp:
        y = do_this(c, y, [("Look for ", False), ("no gaps", True), (" and ", False), ("no overlaps", True), (".", False)])
        y = choice_boxes(c, y, [("A", "Jasmine's array"), ("B", "Roland's array")], size=20, h=50, gap=16)
        fill(c, MARGIN, y - 20, "It has no ___  and no ___ .", size=18, bw=110)
    else:
        y = do_this(c, y, [("Check: ", False), ("no gaps", True), ("  and  ", False), ("no overlaps", True), (".", False)])
        fill(c, MARGIN, y - 4, "Yes. ___'s array can measure the area.", size=15, bw=110)
        fill(c, MARGIN, y - 44, "Why? The squares have no ___ and no ___ .", size=15, bw=100)
        fill(c, MARGIN, y - 84, "The array shows ___ rows × ___ = ___ square units.", size=15, bw=40)
    foot(c, 1)


def e2(c):
    y = start(c)
    y = qtext(c, y, 2, [[("Find the area of the whole poster.", False)]],
              [[("Shen covers part of a poster with a 1 square inch stamp.", False)],
               [("What is the area of the entire poster?", False)]])
    cell = 30
    x = MARGIN + 120
    top = y - 30
    partial_bottom(c, x, top, 8, 5, cell)
    if T.simp:
        count_marks_bl(c, x, top, 8, 5, cell)
        dims(c, x, top, 8 * cell, 5 * cell, right="5 rows", size=14)
        rich_line(c, x, top - 5 * cell - 40, [("8 in each row", True)], 14)
    y = top - 5 * cell - (80 if T.simp else 60)
    y = do_this(c, y, [("5 rows × 8 = ___" if T.simp else "___ rows × ___ in each row = ___", True)])
    if T.simp:
        choice_boxes(c, y, [("A", "13 square inches"), ("B", "40 square inches")], size=20, h=50, gap=16)
    else:
        pick(c, y, "Circle the letter of the correct answer.", [],
             [("A", "13 square inches"), ("B", "25 square inches"), ("C", "40 square inches"), ("D", "64 square inches")])
    foot(c, 2)


def star(c, cx, cy, r):
    p = c.beginPath()
    pts = []
    for k in range(8):
        rr = r if k % 2 == 0 else r * 0.22
        import math
        a = math.pi / 2 + k * math.pi / 4
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.drawPath(p, stroke=0, fill=1)


def partial_bottom(c, x, y, cols, rows, cell):
    """Stamps in the left column and the bottom row (like the poster)."""
    c.setLineWidth(2)
    c.rect(x, y - rows * cell, cols * cell, rows * cell)
    c.setLineWidth(1)
    cells = [(0, j) for j in range(rows)] + [(i, rows - 1) for i in range(1, cols)]
    for i, j in cells:
        c.rect(x + i * cell, y - (j + 1) * cell, cell, cell)
        star(c, x + i * cell + cell / 2, y - j * cell - cell / 2, cell * 0.4)


def count_marks_bl(c, x, y, cols, rows, cell):
    c.setFont("Sans", 10)
    for j in range(rows):
        c.drawRightString(x - 5, y - j * cell - cell / 2 - 3, str(j + 1))
    for i in range(cols):
        c.drawCentredString(x + i * cell + cell / 2, y - rows * cell - 14, str(i + 1))


def e3(c):
    y = start(c)
    y = qtext(c, y, 3, [[("Sarah", True), (": the left rectangle = the two on the right.", False)],
                        [("Elena", True), (": they are not the same.  Who is correct?", False)]],
              [[("Sarah says the rectangle on the left has the same area as", False)],
               [("the sum of the two on the right. Elena says they do not.", False)],
               [("Who is correct? Explain using numbers, pictures, and words.", False)]])
    cell = 24
    x = MARGIN + 30
    top = y - 24
    grid(c, x, top, 7, 5, cell, fill=TILE if T.simp else None, lw=1.2)
    grid(c, x + 7 * cell + 80, top, 5, 4, cell, fill=TILE if T.simp else None, lw=1.2)
    grid(c, x + 7 * cell + 80, top - 4 * cell - 14, 5, 3, cell, fill=TILE if T.simp else None, lw=1.2)
    if T.simp:
        dims(c, x, top, 7 * cell, 5 * cell, top="7", side="5", size=13)
        dims(c, x + 7 * cell + 80, top, 5 * cell, 4 * cell, top="5", right="4", size=13)
        dims(c, x + 7 * cell + 80, top - 4 * cell - 14, 5 * cell, 3 * cell, right="3", size=13)
    y = top - 7 * cell - 40
    rows = (["Left:   5 × 7 = ___", "Right:   4 × 5 = 20     3 × 5 = 15", "20 + 15 = ___"] if T.simp else
            ["Left:   ___ × ___ = ___", "Right:   ___ × ___ = ___     ___ × ___ = ___", "Right total:   ___ + ___ = ___"])
    y = lines(c, MARGIN + 10, y, rows, size=17, gap=38)
    y = do_this(c, y, [("Are the two totals the ", False), ("same", True), ("?", False)])
    if T.simp:
        choice_boxes(c, y, [("A", "Sarah is correct."), ("B", "Elena is correct.")], size=19, h=46, gap=14)
    else:
        fill(c, MARGIN, y - 4, "___ is correct. Both areas are ___ square units.", size=16, bw=90)
    foot(c, 3)


HOUSE_A = [(0, 0), (12, 0), (12, 4), (6, 4), (6, 7), (12, 7), (12, 10), (0, 10)]
HOUSE_B = [(0, 0), (12, 0), (12, 4), (9, 4), (9, 7), (3, 7), (3, 10), (0, 10)]


def house(c, x, y, u, pts, name, splits, labels, parts):
    rich_line(c, x, y + 10 * u + 26, [(name, True)], 15)
    poly(c, pts, x, y, u)
    for (a0, b0, a1, b1) in splits:
        dashed(c, x + a0 * u, y + b0 * u, x + a1 * u, y + b1 * u)
    c.setFont("Sans-Bold", 11)
    for (a, b, t, al) in labels:
        fn = {"c": c.drawCentredString, "r": c.drawRightString, "l": c.drawString}[al]
        fn(x + a * u, y + b * u, t)
    if parts:
        c.setFont("Sans-Bold", 11)
        c.setFillColor(HexColor("#444444"))
        for (a, b, t) in parts:
            c.drawCentredString(x + a * u, y + b * u - 4, t)
        c.setFillColor(black)


def e4(c):
    y = start(c)
    y = qtext(c, y, 4, [[("Which house has the ", False), ("greater", True), (" area?", False)]],
              [[("Mr. and Mrs. Jackson are choosing between two floor plans.", False)],
               [("Which floor plan has the greater area? Show your work.", False)]])
    u = 17
    base = y - 40 - 10 * u
    house(c, MARGIN + 34, base, u, HOUSE_A, "House A", [(0, 7, 6, 7), (0, 4, 6, 4)],
          [(6, -1.0, "12 m", "c"), (-0.4, 5, "10 m", "r"), (12.3, 8.3, "3 m", "l"), (12.3, 1.8, "4 m", "l"),
           (9, 4.3, "6 m", "c"), (6.3, 5.3, "3 m", "l")],
          [(6, 8.5, "12 × 3"), (3, 5.5, "6 × 3"), (6, 2, "12 × 4")] if T.simp else None)
    house(c, MARGIN + 290, base, u, HOUSE_B, "House B", [(3, 0, 3, 7), (9, 0, 9, 4)],
          [(6, -1.0, "12 m", "c"), (-0.4, 5, "10 m", "r"), (1.5, 10.3, "3 m", "c"), (3.3, 8.3, "3 m", "l"),
           (10.5, 4.3, "3 m", "c"), (12.3, 1.8, "4 m", "l"), (6, 7.3, "6 m", "c")],
          [(1.5, 5, "3 × 10"), (6, 3.5, "6 × 7"), (10.5, 2, "3 × 4")] if T.simp else None)
    y = base - 46
    if T.simp:
        rows = ["A:  36 + 18 + 48 = ___ sq m", "B:  30 + 42 + 12 = ___ sq m"]
    else:
        rows = ["House A:  ___ + ___ + ___ = ___ sq m", "House B:  ___ + ___ + ___ = ___ sq m"]
    y = lines(c, MARGIN + 10, y, rows, size=17, gap=38)
    y = do_this(c, y, [("Split", True), (" at the dashed lines. Find each part. ", False), ("Add", True), (".", False)])
    if T.simp:
        choice_boxes(c, y, [("A", "House A"), ("B", "House B")], size=20, h=44, gap=12)
    else:
        lines(c, MARGIN, y - 4, ["House ___ has the greater area by ___ square meters."], size=16)
    foot(c, 4)


def rooms(c, x, y, cell, simp):
    """Left room 7 x 8, right room 6 x 5, sharing the bottom edge. (x, y) = bottom-left."""
    poly(c, [(0, 0), (13, 0), (13, 5), (7, 5), (7, 8), (0, 8)], x, y, cell, fill=white)
    c.line(x + 7 * cell, y, x + 7 * cell, y + 5 * cell)
    if simp:
        grid(c, x, y + 8 * cell, 7, 8, cell, fill=TILE, lw=0.6)
        grid(c, x + 7 * cell, y + 5 * cell, 6, 5, cell, fill=HexColor("#F3F3F3"), lw=0.6)
        c.setLineWidth(2)
        c.rect(x, y, 7 * cell, 8 * cell)
        c.rect(x + 7 * cell, y, 6 * cell, 5 * cell)
        c.setLineWidth(1)
    else:
        c.setFillColor(TILE)
        for j in range(8):
            c.rect(x, y + j * cell, cell, cell, fill=1)
        for i in range(13):
            c.rect(x + i * cell, y, cell, cell, fill=1)
        for j in range(5):
            c.rect(x + 12 * cell, y + j * cell, cell, cell, fill=1)
        c.setFillColor(black)


def e5(c):
    y = start(c)
    y = qtext(c, y, 5, [[("Find the ", False), ("total", True), (" area of both rooms.", False)]],
              [[("Maria draws a diagram of two rooms.", False)],
               [("What is the total area of the carpeting in square feet?", False)],
               [("Show how you found your answer.", False)]])
    cell = 22
    x = MARGIN + 60
    base = y - 40 - 8 * cell
    rooms(c, x, base, cell, T.simp)
    c.setFillColor(TILE)
    c.rect(x + 13 * cell + 30, base + 8 * cell - 20, 18, 18, fill=1)
    c.setFillColor(black)
    rich_line(c, x + 13 * cell + 54, base + 8 * cell - 16, [("= 1 square foot", False)], 12)
    if T.simp:
        dims(c, x, base + 8 * cell, 7 * cell, 8 * cell, top="7", side="8", size=14)
        dims(c, x + 7 * cell, base + 5 * cell, 6 * cell, 5 * cell, top="6", right="5", size=14)
    y = base - 36
    rows = (["Left room:   8 × 7 = ___", "Right room:   5 × 6 = ___", "___ + ___ = ___ square feet"] if T.simp else
            ["Left room:   ___ × ___ = ___", "Right room:   ___ × ___ = ___", "Total:   ___ + ___ = ___ square feet"])
    y = lines(c, MARGIN + 10, y, rows, size=17, gap=40)
    do_this(c, y, [("Find each room. Then ", False), ("add", True)] + ([(" with the column frame:", False)] if T.simp else [(".", False)]))
    if T.simp:
        from topic_e_simple import column
        column(c, W - MARGIN - 130, y - 30, [56, 30], "+", cw=30)
    foot(c, 5)


PLANS = [("F", 10, 2), ("G", 12, 2), ("H", 8, 3), ("J", 6, 4)]


def e6(c):
    y = start(c)
    y = qtext(c, y, 6, [[("24", True), (" plants need ", False), ("24", True), (" square feet.", False)],
                        [("Which plan does ", False), ("NOT", True), (" have enough space?", False)]],
              [[("Zara plants ", False), ("24", True), (" tomato plants. Each needs 1 square foot.", False)],
               [("Which plan does ", False), ("NOT", True), (" have the space needed?", False)]])
    plans = [PLANS[0], PLANS[2]] if T.simp else PLANS
    cell = 16
    y -= 6
    for k, (name, cols, rows) in enumerate(plans):
        hgt = rows * cell
        c.setStrokeColor(SOFT)
        c.roundRect(MARGIN + 10, y - hgt - 18, W - 2 * MARGIN - 20, hgt + 28, 8)
        c.setStrokeColor(black)
        c.setFont("Sans-Bold", 16)
        c.drawString(MARGIN + 22, y - hgt / 2 - 8, name)
        grid(c, MARGIN + 54, y - 4, cols, rows, cell, fill=TILE, lw=1)
        fill(c, MARGIN + 54 + 12 * cell + 24, y - hgt / 2 - 8,
             f"{rows} × {cols} = ___" if T.simp else "___ × ___ = ___", size=17, bw=40)
        y -= hgt + 28 + 16
    y = do_this(c, y, [("Find the plan that is ", False), ("not 24", True), (".", False)])
    if T.simp:
        choice_boxes(c, y, [("F", "Plan F"), ("H", "Plan H")], size=20, h=44, gap=12)
    else:
        rich_line(c, MARGIN, y, [("Circle the letter:     F      G      H      J", True)], 17)
    foot(c, 6)


def e7(c):
    y = start(c)
    y = qtext(c, y, 7, [[("9", True), (" rows.  ", False), ("15", True), (" tiles in each row.", False)],
                        [("What is the area of the ceiling?", False)]],
              [[("Each square tile covers 1 square foot of the ceiling.", False)],
               [("Luis counts ", False), ("9", True), (" rows, and each row has ", False), ("15", True), (" tiles.", False)],
               [("What is the area of the ceiling in square feet?", False)]])
    cell = 15
    x = MARGIN + 50
    top = y - 10
    grid(c, x, top, 10, 9, cell, fill=TILE, lw=0.7)
    grid(c, x + 10 * cell + 8, top, 5, 9, cell, fill=HexColor("#F6F6F6"), lw=0.7)
    dims(c, x, top, 10 * cell, 9 * cell, top="10", side="9 rows", size=13)
    dims(c, x + 10 * cell + 8, top, 5 * cell, 9 * cell, top="5", size=13)
    tx = x + 15 * cell + 50
    rows = (["9 × 10 = 90", "9 × 5 = 45", "90 + 45 = ___"] if T.simp else
            ["9 × 10 = ___", "9 × 5 = ___", "___ + ___ = ___"])
    lines(c, tx, top - 22, rows, size=18, gap=38)
    y = top - 9 * cell - 34
    y = do_this(c, y, [("Break 15 into ", False), ("10", True), (" and ", False), ("5", True), (". Then ", False),
                       ("add", True), (".", False)])
    if T.simp:
        choice_boxes(c, y, [("A", "135 square feet"), ("B", "24 square feet")], size=20, h=50, gap=16)
    else:
        pick(c, y, "Circle the letter of the correct answer.", [],
             [("A", "24 square feet"), ("B", "126 square feet"), ("C", "135 square feet"), ("D", "150 square feet")])
    foot(c, 7)


if __name__ == "__main__":
    build(("Topic A Progress Check", "Module 4, Topic A:", "G3_M4_TopicA_Check"), [a1, a2, a3, a4])
    build(("Topic B Progress Check", "Module 4, Topic B:", "G3_M4_TopicB_Check"), [b1, b2, b3, b4])
    build(("End-of-Module Assessment", "Module 4:", "G3_M4_EndOfModule"), [e1, e2, e3, e4, e5, e6, e7], paper=True)
