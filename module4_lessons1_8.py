"""Grade 3 Module 4 (Multiplication and Area), Lessons 1-8: MODIFIED and SIMPLIFIED.

MODIFIED   = every book problem, same page numbers, problem numbers and letters; number-sentence frames,
             side-length labels and pictures that set up the problem.
SIMPLIFIED = same class pages, students write what the class is doing with more of the frame filled in.
             Every EXIT TICKET is scaled down: 1 lesson problem + a 6-problem Skill Check
             (2 add with regrouping, 2 subtract with regrouping, 1 x, 1 ÷) + a score box.

Run: python3 module4_lessons1_8.py  ->  G3_M4_L1-8_Modified.pdf, G3_M4_L1-8_Simplified.pdf
"""
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from area_kit import DARK_TILE, TILE, box, count_marks, dashed, dims, grid, partial, poly
from build_module2 import MARGIN, W, footer, header, rich_line
from modified_test_kit import SOFT, dot_groups, strip, brace_under
from test_builder import fill
from topic_e_simple import column

CM = 28.35
INCH = 72.0
STEP_BG = HexColor("#F2F2F2")


class M:
    simp = False


OBJ = {1: "Relate side lengths to the number of tiles on a side.",
       2: "Form rectangles by tiling with unit squares to make arrays.",
       3: "Draw rows and columns to find the area of a rectangle given an incomplete array.",
       4: "Interpret area models to form rectangular arrays.",
       5: "Find area using multiplication: number of rows × square units in each row.",
       6: "Analyze different rectangles and reason about their area.",
       7: "Find areas by decomposing into rectangles or completing composite figures to form rectangles.",
       8: "Find areas by decomposing into rectangles or completing composite figures to form rectangles."}


# ------------------------------------------------------------------ basics

def parts(s):
    """'Mara uses *15* tiles' -> rich_line parts (text between * is bold)."""
    out = []
    for k, chunk in enumerate(s.split("*")):
        if chunk:
            out.append((chunk, k % 2 == 1))
    return out


def top(c, title):
    return header(c, title, suffix=" (Simplified)" if M.simp else " (Modified)", unit="3 • 4")


def bottom(c, lesson, page):
    footer(c, lesson, OBJ[lesson], page)


def q(c, y, num, lines, size=None, lead=None):
    """Problem number in bold, then lines of text (with *bold* markup)."""
    size = size or (15 if M.simp else 13.5)
    lead = lead or size + 7
    room = W - 2 * MARGIN - (26 if num else 0)
    for k, s in enumerate(lines):
        sz = size
        while sz > 10 and c.stringWidth(s.replace("*", ""), "Sans", sz) * 1.06 > room:
            sz -= 0.5
        if k == 0 and num:
            rich_line(c, MARGIN, y, [(num, True)], size)
        rich_line(c, MARGIN + (26 if num else 0), y, parts(s), sz)
        y -= lead
    return y


def fr(c, x, y, text, size=None, bw=None):
    """Frame line; shrinks itself so it never runs past the right margin."""
    size = size or (16 if M.simp else 14)
    bw = bw or (42 if M.simp else 38)
    n = text.count("___")
    while size > 9:
        width = c.stringWidth(text.replace("___", ""), "Sans-Bold", size) + n * (bw + 6)
        if x + width <= W - MARGIN:
            break
        size -= 0.5
        bw = max(22, bw - 2)
    return fill(c, x, y, text, size=size, bw=bw)


def frames(c, x, y, rows, gap=None, size=None, bw=None):
    gap = gap or (34 if M.simp else 30)
    for r in rows:
        fr(c, x, y, r, size, bw)
        y -= gap
    return y


def do(c, y, s, size=None):
    size = size or (14 if M.simp else 13)
    c.setFillColor(STEP_BG)
    c.roundRect(MARGIN, y - 9, W - 2 * MARGIN, 28, 6, stroke=0, fill=1)
    c.setFillColor(black)
    rich_line(c, MARGIN + 10, y, [("Do this: ", True)] + parts(s), size)
    return y - 38


def rule(c, y):
    c.setStrokeColor(SOFT)
    c.line(MARGIN, y, W - MARGIN, y)
    c.setStrokeColor(black)
    return y - 22


def rwd(c, y):
    """Read-Draw-Write reminder for application problems."""
    rich_line(c, MARGIN, y, [("Read", True), ("   →   ", False), ("Draw", True), ("   →   ", False), ("Write", True)], 13)
    return y - 26


def cm_rect(c, x, y, wcm, hcm, unit=CM, ticks=True, tiles=False, fill_=None, label=None):
    """True-size rectangle (top-left at x, y). ticks: small marks every unit; tiles: light grid inside."""
    w, h = wcm * unit, hcm * unit
    if tiles:
        grid(c, x, y, int(wcm), int(hcm), unit, fill=fill_ or HexColor("#F3F3F3"), lw=0.5)
    c.setLineWidth(2)
    c.rect(x, y - h, w, h)
    c.setLineWidth(1)
    if ticks:
        for i in range(1, int(wcm)):
            c.line(x + i * unit, y, x + i * unit, y - 5)
            c.line(x + i * unit, y - h, x + i * unit, y - h + 5)
        for j in range(1, int(hcm)):
            c.line(x, y - j * unit, x + 5, y - j * unit)
            c.line(x + w, y - j * unit, x + w - 5, y - j * unit)
    if label:
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(x + w / 2, y - h / 2 - 4, label)
    return y - h


def tiles_outline(c, x, y, cols, rows, cell, labels=True, fill_=TILE):
    """Grid of tiles with numbers along the top and side (Simplified)."""
    grid(c, x, y, cols, rows, cell, fill=fill_, lw=0.8)
    c.setLineWidth(2)
    c.rect(x, y - rows * cell, cols * cell, rows * cell)
    c.setLineWidth(1)
    if labels:
        count_marks(c, x, y, cols, rows, cell, size=8 if cell < 16 else 9)
    return y - rows * cell


def dot_array(c, x, y, rows, cols, gap=16, r=5):
    c.setFillColor(HexColor("#333333"))
    for i in range(rows):
        for j in range(cols):
            c.circle(x + j * gap, y - i * gap, r, stroke=0, fill=1)
    c.setFillColor(black)
    return y - (rows - 1) * gap


# ------------------------------------------------------------------ SKILL CHECK (Simplified exit tickets)

SKILLS = {
    1: ([247, 136], [358, 275], [523, 148], [640, 257], (3, 4), (12, 3)),
    2: ([365, 218], [476, 157], [432, 119], [705, 368], (4, 5), (15, 5)),
    3: ([184, 239], [567, 248], [614, 237], [830, 465], (2, 6), (18, 3)),
    4: ([428, 355], [279, 446], [752, 384], [903, 526], (5, 3), (20, 4)),
    5: ([536, 187], [649, 268], [481, 295], [600, 234], (3, 6), (24, 4)),
    6: ([317, 468], [485, 376], [925, 648], [710, 352], (4, 4), (21, 3)),
    7: ([658, 177], [294, 539], [563, 286], [804, 437], (2, 7), (14, 2)),
    8: ([389, 425], [547, 386], [672, 395], [900, 463], (3, 5), (18, 3)),
}


def skill_check(c, y, lesson):
    a1, a2, s1, s2, (mr, mc), (dt, dg) = SKILLS[lesson]
    c.setFillColor(HexColor("#333333"))
    c.roundRect(MARGIN, y - 6, W - 2 * MARGIN, 24, 6, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Sans-Bold", 14)
    c.drawString(MARGIN + 10, y, "Skill Check")
    c.setFont("Sans", 11)
    c.drawRightString(W - MARGIN - 10, y, "Line up the places. Regroup in the little box.")
    c.setFillColor(black)
    y -= 26
    for k, (nums, op) in enumerate(((a1, "+"), (a2, "+"), (s1, "−"), (s2, "−"))):
        x = MARGIN + 8 + k * 132
        c.setFont("Sans-Bold", 13)
        c.drawString(x - 6, y - 14, f"{k + 1}")
        column(c, x + 14, y, nums, op, cw=27, places=3)
    y -= 128
    # 5: multiplication with an array     6: division with equal groups
    c.setFont("Sans-Bold", 13)
    c.drawString(MARGIN + 2, y, "5")
    bot5 = dot_array(c, MARGIN + 30, y + 4, mr, mc, gap=15, r=4.5)
    fr(c, MARGIN + 30 + mc * 15 + 16, y - (mr - 1) * 7.5 - 4, f"{mr} rows of {mc}", size=13, bw=30)
    fr(c, MARGIN + 30, bot5 - 28, f"{mr} × {mc} = ___", size=16, bw=44)
    c.setFont("Sans-Bold", 13)
    c.drawString(MARGIN + 270, y, "6")
    per = dt // dg
    dot_groups(c, MARGIN + 300, y + 4, dg, per, r=4, gap=11, group_gap=14)
    bot6 = y + 4 - ((per + 2) // 3) * 11 - 4
    fr(c, MARGIN + 300, bot6 - 22, f"{dt} ÷ {dg} = ___ in each group", size=15, bw=40)
    y = min(bot5 - 24, bot6 - 22) - 30
    # score box
    c.setLineWidth(1.5)
    c.roundRect(MARGIN + 90, y - 26, W - 2 * MARGIN - 180, 36, 8)
    c.setLineWidth(1)
    fill(c, MARGIN + 110, y - 13, "Score:  ___ / 6 correct  =  ___ %", size=16, bw=40)
    rich_line(c, MARGIN + 110, y - 40, [("Goal: 4 or more correct (60%)", False)], 11)
    return y - 50


def exit_simplified(c, lesson, page, lesson_problem):
    """Scaled-down exit ticket: 1 lesson problem + Skill Check."""
    y = top(c, f"Lesson {lesson} Exit Ticket")
    y = lesson_problem(c, y)
    skill_check(c, min(y - 6, 410), lesson)
    bottom(c, lesson, page)


# ================================================================== LESSON 1

def p3(c):
    y = top(c, "Lesson 1 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Mara uses *15* square centimeter tiles to make a rectangle.",
                     "Ashton uses *9* square centimeter tiles to make a rectangle."])
    y = q(c, y - 4, "a.", ["Draw what Mara's and Ashton's rectangles might look like."])
    cell = 18
    if M.simp:
        rich_line(c, MARGIN + 30, y - 4, [("Mara: 15 tiles", True)], 13)
        tiles_outline(c, MARGIN + 30, y - 22, 5, 3, cell)
        rich_line(c, MARGIN + 290, y - 4, [("Ashton: 9 tiles", True)], 13)
        tiles_outline(c, MARGIN + 290, y - 22, 3, 3, cell)
        y -= 22 + 3 * cell + 22
        frames(c, MARGIN + 30, y, ["3 rows × 5 = ___"], size=15)
        frames(c, MARGIN + 290, y, ["3 rows × 3 = ___"], size=15)
        y -= 50
    else:
        grid(c, MARGIN + 30, y - 8, 24, 7, cell, lw=0.3)
        y -= 8 + 7 * cell + 26
        frames(c, MARGIN + 30, y, ["Mara:  ___ rows × ___ = 15", "Ashton:  ___ rows × ___ = 9"])
        y -= 70
    y = q(c, y, "b.", ["Whose rectangle has a bigger area? How do you know?"])
    if M.simp:
        frames(c, MARGIN + 30, y - 6, ["15  ○  9     (write > or <)", "___'s rectangle is bigger. It has more ___."], bw=80)
    else:
        frames(c, MARGIN + 30, y - 6, ["___  ○  ___     (write > or <)",
                                       "___'s rectangle has a bigger area because it has more ___."], bw=80)
    bottom(c, 1, 3)


def p5(c):
    y = top(c, "Lesson 1 Problem Set")
    y = q(c, y, "1.", ["Use a ruler. Measure the sides in *centimeters*. Mark each centimeter.",
                       "Connect the marks to show the square units. Count the squares."])
    x = MARGIN + 40
    cm_rect(c, x, y - 4, 7, 2, CM, ticks=M.simp, tiles=M.simp)
    if M.simp:
        count_marks(c, x, y - 4, 7, 2, CM, size=9)
    fr(c, x + 7 * CM + 30, y - 34, "2 rows × 7 = ___ sq cm" if M.simp else "___ cm × ___ cm = ___ sq cm")
    y -= 2 * CM + 30
    y = rule(c, y)
    y = q(c, y, "2.", ["Use a ruler. Measure the sides in *inches*. Mark each inch.",
                       "Connect the marks. Count the squares."])
    cm_rect(c, x, y - 4, 2, 3, INCH, ticks=M.simp, tiles=M.simp)
    if M.simp:
        count_marks(c, x, y - 4, 2, 3, INCH, size=9)
    fr(c, x + 2 * INCH + 30, y - 100, "3 rows × 2 = ___ sq in" if M.simp else "___ in × ___ in = ___ sq in")
    y -= 3 * INCH + 24
    y = rule(c, y)
    y = q(c, y, "3.", ["Mariana uses square centimeter tiles. Label each side length.",
                       "Then count the tiles to find the total area."])
    grid(c, x + 30, y - 10, 4, 3, CM, fill=TILE)
    if M.simp:
        dims(c, x + 30, y - 10, 4 * CM, 3 * CM, top="4 cm", side="3 cm", size=13)
    else:
        dims(c, x + 30, y - 10, 4 * CM, 3 * CM, top="___ cm", side="___ cm", size=13)
    fr(c, x + 30 + 4 * CM + 50, y - 50, "3 × 4 = ___ sq cm" if M.simp else "Total area: ___ sq cm")
    bottom(c, 1, 5)


def p6(c):
    y = top(c, "Lesson 1 Problem Set")
    y = q(c, y, "4.", ["Each □ is 1 square centimeter. Saffron says the side length is *4* cm.",
                       "Kevin says the side length is *5* cm. Who is correct? How do you know?"])
    x = MARGIN + 60
    grid(c, x, y - 18, 5, 4, CM, fill=TILE if M.simp else None)
    c.setLineWidth(2)
    c.rect(x, y - 18 - 4 * CM, 5 * CM, 4 * CM)
    c.setLineWidth(1)
    if M.simp:
        count_marks(c, x, y - 18, 5, 4, CM, size=9)
    tx = x + 5 * CM + 40
    if M.simp:
        frames(c, tx, y - 30, ["Across: ___ cm", "Down: ___ cm", "Both are correct!", "They counted different ___."], bw=50)
    else:
        frames(c, tx, y - 30, ["Count across: ___ cm", "Count down: ___ cm", "Who is correct? ___",
                               "Why? ___"], bw=70)
    y -= 18 + 4 * CM + 24
    y = rule(c, y)
    y = q(c, y, "5.", ["Use square centimeter tiles *and* square inch tiles to find the area.",
                       "Which works best? Why?"])
    cm_rect(c, x, y - 6, 3, 1, INCH, ticks=False, tiles=M.simp, fill_=HexColor("#F3F3F3"))
    if M.simp:
        count_marks(c, x, y - 6, 3, 1, INCH, size=9)
    y -= INCH + 34
    if M.simp:
        y = frames(c, x - 30, y, ["Inch tiles:  1 row × 3 = ___ square inches",
                                  "Inch tiles fit with no ___ or overlaps.  (Circle: inch  /  cm)"], bw=50)
    else:
        y = frames(c, x - 30, y, ["Inch tiles: ___ × ___ = ___ sq in   (gaps?  yes / no)",
                                  "Cm tiles:   do they fit with no gaps?  yes / no",
                                  "___ tiles work best because ___"], bw=44)
    y = rule(c, y + 6)
    y = q(c, y, "6.", ["How does knowing side lengths *A* and *B* help you find *C* and *D*?"])
    bx, by = MARGIN + 80, y - 20
    box(c, bx, by, 150, 70)
    c.setFont("Sans-Bold", 13)
    c.drawCentredString(bx + 75, by + 6, "B")
    c.drawRightString(bx - 6, by - 40, "A")
    c.drawString(bx + 156, by - 40, "C")
    c.drawCentredString(bx + 75, by - 86, "D")
    frames(c, bx + 210, by - 20, ["Opposite sides are ___.", "C = ___      D = ___"], bw=60)
    bottom(c, 1, 6)


def p7_mod(c):
    y = top(c, "Lesson 1 Exit Ticket")
    y = q(c, y, "1.", ["Label the side lengths of each rectangle.", "Then match it to its total area."])
    x = MARGIN + 50
    rows = [("a.", 3, 2, CM, "cm"), ("b.", 6, 2, CM, "cm"), ("c.", 5, 1, INCH * 0.5, "in")]
    areas = ["12 square centimeters", "5 square inches", "6 square centimeters"]
    for k, (lab, w_, h_, u, unit) in enumerate(rows):
        rich_line(c, MARGIN, y - 14, [(lab, True)], 14)
        if unit == "in":
            grid(c, x, y, 5, 1, 40)
            c.setFont("Sans", 9)
            c.drawString(x, y - 40 - 12, "(each tile is 1 square inch)")
            hh = 40
        else:
            grid(c, x, y, w_, h_, CM)
            hh = h_ * CM
        c.setFont("Sans-Bold", 13)
        c.drawString(W - MARGIN - 150, y - hh / 2 - 4, areas[k])
        c.circle(W - MARGIN - 160, y - hh / 2, 4, fill=1)
        c.circle(x + (200 if unit == "in" else w_ * CM) + 14, y - hh / 2, 4, fill=1)
        y -= hh + (36 if unit == "in" else 22)
    y = q(c, y, "", ["Draw a line from each rectangle to its area."], size=12)
    y = rule(c, y + 4)
    y = q(c, y, "2.", ["Diego uses square centimeter tiles. Label each side length.",
                       "Then count the tiles to find the total area."])
    grid(c, x + 30, y - 18, 5, 4, CM, fill=TILE)
    dims(c, x + 30, y - 18, 5 * CM, 4 * CM, top="___ cm", side="___ cm", size=13)
    fr(c, x + 30 + 5 * CM + 40, y - 70, "Total area: ___ sq cm")
    bottom(c, 1, 7)


def p7_simp(c):
    def lesson(c, y):
        y = q(c, y, "2.", ["Diego uses square centimeter tiles.", "Count the tiles. Find the area."])
        x = MARGIN + 60
        tiles_outline(c, x, y - 14, 5, 4, 24)
        dims(c, x, y - 14, 120, 96, right="4 rows")
        fr(c, x + 200, y - 50, "4 rows × 5 = ___ sq cm")
        return y - 14 - 96 - 20
    exit_simplified(c, 1, 7, lesson)


# ================================================================== LESSON 2

def p9(c):
    y = top(c, "Lesson 2 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Candice uses square centimeter tiles. She says the sides are *5* cm and *7* cm.",
                     "Luis uses a ruler. He says the sides are *5* cm and *6* cm.",
                     "Who is right? How do you know?"])
    x = MARGIN + 60
    top_y = y - 14
    cm_rect(c, x, top_y, 5, 6, CM, ticks=True, tiles=M.simp)
    # Candice's uneven rows (7 rows squeezed in)
    if not M.simp:
        c.setStrokeColor(SOFT)
        for j in range(1, 7):
            c.line(x, top_y - j * 6 * CM / 7, x + 5 * CM, top_y - j * 6 * CM / 7)
        for i in range(1, 5):
            c.line(x + i * CM, top_y, x + i * CM, top_y - 6 * CM)
        c.setStrokeColor(black)
    else:
        count_marks(c, x, top_y, 5, 6, CM, size=9)
    tx = x + 5 * CM + 50
    if M.simp:
        frames(c, tx, top_y - 20, ["Across: ___ cm", "Down: ___ cm", "5 × 6 = ___ sq cm",
                                   "___ is right.  (Candice / Luis)", "Candice's tiles were not ___ size."], bw=60)
    else:
        frames(c, tx, top_y - 20, ["Measure across: ___ cm", "Measure down: ___ cm", "___ cm × ___ cm = ___ sq cm",
                                   "___ is right because ___"], bw=60)
    bottom(c, 2, 9)


L2_RECTS = [("a.", 6, 3, "18"), ("b.", 8, 3, "24"), ("c.", 5, 4, None), ("d.", 5, 4, "20"), ("e.", 6, 3, "18"),
            ("f.", 3, 3, None)]


def p11(c):
    y = top(c, "Lesson 2 Problem Set")
    y = q(c, y, "1.", ["Use the centimeter side of a ruler to draw in the tiles. Find the unknown side",
                       "length or skip-count to find the area. Then complete the equation."])
    for row in range(3):
        yy = y - 6
        hmax = 0
        for col in range(2):
            lab, w_, h_, area = L2_RECTS[row * 2 + col]
            x = MARGIN + 24 + col * 262
            rich_line(c, x - 22, yy - 12, [(lab, True)], 13)
            cm_rect(c, x, yy, w_, h_, CM, ticks=True, tiles=M.simp)
            if M.simp:
                txt = f"{h_} × ___ = {area}" if area else f"{h_} × {w_} = ___"
            else:
                txt = f"___ cm × ___ cm = {area} sq cm" if area else "___ cm × ___ cm = ___ sq cm"
            fr(c, x, yy - h_ * CM - 20, txt, size=13 if not M.simp else 15, bw=30)
            hmax = max(hmax, h_ * CM)
        y = yy - hmax - 40
    bottom(c, 2, 11)


def p12(c):
    y = top(c, "Lesson 2 Problem Set")
    y = q(c, y, "2.", ["Lindsey makes a rectangle with *35* square inch tiles in *5* equal rows.",
                       "What are the side lengths?"])
    if M.simp:
        dot_array(c, MARGIN + 40, y - 6, 5, 7, gap=15, r=5)
        frames(c, MARGIN + 190, y - 20, ["35 ÷ 5 = ___", "Sides: 5 in and ___ in"])
    else:
        y2 = strips(c, MARGIN + 30, y, 5)
        frames(c, MARGIN + 300, y - 20, ["35 ÷ 5 = ___", "Sides: ___ in and ___ in"])
    y -= 100
    y = rule(c, y)
    y = q(c, y, "3.", ["Mark has *24* square inch tiles. One array uses *18* tiles.",
                       "He uses the rest for a second array. Draw both. Write a multiplication sentence."])
    if M.simp:
        dot_array(c, MARGIN + 40, y - 6, 3, 6, gap=15, r=5)
        dot_array(c, MARGIN + 190, y - 6, 2, 3, gap=15, r=5)
        frames(c, MARGIN + 270, y - 10, ["24 − 18 = ___ tiles left", "3 × 6 = 18      2 × 3 = ___"])
    else:
        frames(c, MARGIN + 30, y - 10, ["Tiles left:  24 − 18 = ___", "Array 1:  ___ × ___ = 18",
                                        "Array 2:  ___ × ___ = ___"])
    y -= 110
    y = rule(c, y)
    y = q(c, y, "4.", ["Leon makes a rectangle with *32* square centimeter tiles in *4* equal rows."])
    y = q(c, y, "a.", ["How many tiles are in each row?"])
    if M.simp:
        dot_array(c, MARGIN + 40, y - 6, 4, 8, gap=14, r=4.5)
        fr(c, MARGIN + 200, y - 24, "32 ÷ 4 = ___ tiles in each row")
    else:
        fr(c, MARGIN + 30, y - 10, "32 ÷ 4 = ___      Check: 4 × ___ = 32")
    y -= 70
    y = q(c, y, "b.", ["Can Leon put all *32* tiles into *6* equal rows? Explain."])
    if M.simp:
        frames(c, MARGIN + 30, y - 6, ["6 × 5 = 30      6 × 6 = 36", "Is 32 in the 6s?   yes  /  no"])
    else:
        frames(c, MARGIN + 30, y - 6, ["Count by 6s: 6, 12, 18, 24, ___, ___", "Is 32 a multiple of 6? ___   because ___"],
               bw=60)
    bottom(c, 2, 12)


def strips(c, x, y, n, label="?"):
    for k in range(n):
        strip(c, x, y - k * 18, f"row {k + 1}", [label], 150, h=16, size=11, label_w=56)
    return y - n * 18


def p13_mod(c):
    y = top(c, "Lesson 2 Exit Ticket")
    y = q(c, y, "", ["Darren has *28* square centimeter tiles. He puts them in *7* equal rows.",
                     "Draw Darren's rectangle. Label the side lengths.",
                     "Write a multiplication sentence to find the total area."])
    grid(c, MARGIN + 30, y - 10, 14, 9, 22, lw=0.3)
    y -= 10 + 9 * 22 + 30
    frames(c, MARGIN + 30, y, ["28 ÷ 7 = ___ tiles in each row", "Side lengths: ___ cm and ___ cm",
                               "___ × ___ = ___ square centimeters"])
    bottom(c, 2, 13)


def p13_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["*28* tiles in *7* equal rows.", "How many in each row?"])
        dot_array(c, MARGIN + 50, y - 4, 7, 4, gap=14, r=4.5)
        frames(c, MARGIN + 160, y - 20, ["28 ÷ 7 = ___", "7 × ___ = 28 sq cm"])
        return y - 6 * 14 - 30
    exit_simplified(c, 2, 13, lesson)


# ================================================================== LESSON 3

def p15(c):
    y = top(c, "Lesson 3 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Huma has *4* bags of square inch tiles with *23* tiles in each bag.",
                     "She covers a rectangle. She has *4* tiles left.",
                     "What is the area of the rectangle?"])
    for k in range(4):
        strip(c, MARGIN + 20, y - 4 - k * 30, f"bag {k + 1}", ["23"], 200, h=26, size=14, label_w=60)
    brace_under(c, MARGIN + 80, MARGIN + 280, y - 4 - 4 * 30 + 2, "4 × 23", size=14)
    y -= 4 + 4 * 30 + 50
    if M.simp:
        frames(c, MARGIN + 30, y, ["4 × 20 = 80      4 × 3 = 12", "80 + 12 = ___ tiles", "___ − 4 = ___ square inches"])
    else:
        frames(c, MARGIN + 30, y, ["4 × 20 = ___      4 × 3 = ___", "___ + ___ = ___ tiles in all",
                                   "___ − 4 = ___ tiles used",
                                   "The area is ___ square inches."])
    bottom(c, 3, 15)


L3_ITEMS = [("a.", 6, 5), ("b.", 7, 3), ("c.", 3, 5), ("d.", 5, 4), ("e.", 6, 2), ("f.", 3, 4)]
L3_DONE = [(3, 5), (5, 4), (6, 2), (3, 4), (6, 5), (7, 3)]


def p17(c):
    y = top(c, "Lesson 3 Problem Set")
    y = q(c, y, "1.", ["Each □ is 1 square centimeter. Draw to find the rows and columns.",
                       "Match it to its completed array. Then fill in the equation."])
    cell = 13
    x = MARGIN + 26
    for k, (lab, cols, rows) in enumerate(L3_ITEMS):
        rich_line(c, MARGIN, y - 12, [(lab, True)], 13)
        partial(c, x, y - 2, cols, rows, cell, fill=TILE)
        if M.simp:
            grid(c, x, y - 2, cols, rows, cell, lw=0.3)
            txt = f"{rows} cm × {cols} cm = ___ sq cm"
        else:
            txt = "___ cm × ___ cm = ___ sq cm"
        fr(c, x + 7 * cell + 14, y - rows * cell / 2 - 6, txt, size=13 if not M.simp else 14, bw=28)
        if not M.simp:
            cols2, rows2 = L3_DONE[k]
            grid(c, W - MARGIN - 7 * cell, y - 2, cols2, rows2, cell, lw=0.6)
            c.circle(W - MARGIN - 7 * cell - 10, y - 2 - rows2 * cell / 2, 3, fill=1)
        y -= max(rows, (L3_DONE[k][1] if not M.simp else 0)) * cell + 22
    if M.simp:
        rich_line(c, MARGIN, y, [("The light lines show the whole array. Count the rows and columns.", False)], 12)
    else:
        rich_line(c, MARGIN, y, [("Draw a line from each array to the completed array on the right.", False)], 12)
    bottom(c, 3, 17)


def p18(c):
    y = top(c, "Lesson 3 Problem Set")
    y = q(c, y, "2.", ["Sheena skip-counts by sixes. She says there are *42* square units.",
                       "Is she right? Explain."])
    cell = 16
    x = MARGIN + 40
    if M.simp:
        tiles_outline(c, x, y - 12, 8, 6, cell)
        frames(c, x + 8 * cell + 40, y - 30, ["6 rows × 8 = ___", "Sheena said 42.", "Is she right?  yes  /  no"])
    else:
        partial(c, x, y - 2, 8, 6, cell)
        frames(c, x + 8 * cell + 40, y - 20, ["___ rows × ___ = ___ square units", "Is Sheena right? ___",
                                              "Because ___"], bw=60)
    y -= 6 * cell + 40
    y = rule(c, y)
    y = q(c, y, "3.", ["Brandon's tile floor has a rug on it. How many tiles are on the floor,",
                       "including the tiles under the rug?"])
    cell = 15
    grid(c, x, y - 12, 10, 9, cell)
    c.setFillColor(DARK_TILE)
    c.rect(x + 3 * cell, y - 12 - 9 * cell, 4 * cell, 9 * cell, fill=1)
    c.setFillColor(black)
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(x + 5 * cell, y - 12 - 4.5 * cell, "rug")
    if M.simp:
        count_marks(c, x, y - 12, 10, 9, cell, size=8)
    frames(c, x + 10 * cell + 40, y - 40, ["9 rows × 10 = ___ tiles"] if M.simp else
           ["___ rows × ___ = ___ tiles"])
    y -= 9 * cell + 44
    y = rule(c, y)
    y = q(c, y, "4.", ["Abdul makes a window with square inch glass tiles.",
                       "How many *more* tiles does he need to finish? Explain."])
    partial(c, x, y - 6, 6, 7, cell, fill=TILE)
    if M.simp:
        grid(c, x, y - 6, 6, 7, cell, lw=0.3)
        frames(c, x + 6 * cell + 50, y - 26, ["7 rows × 6 = ___ in all", "Tiles shown: 12", "___ − 12 = ___ more"])
    else:
        frames(c, x + 6 * cell + 50, y - 26, ["All: ___ × ___ = ___", "Shown: ___ tiles",
                                              "___ − ___ = ___ more tiles"])
    bottom(c, 3, 18)


def rug_floor(c, x, y, cell, marks):
    grid(c, x, y, 10, 8, cell)
    c.setFillColor(DARK_TILE)
    c.setLineWidth(2)
    c.rect(x + 2 * cell, y - 7 * cell, 6 * cell, 6 * cell, fill=1)
    c.setLineWidth(1)
    c.setFillColor(black)
    c.setFont("Sans-Bold", 12)
    c.drawCentredString(x + 5 * cell, y - 4 * cell, "rug")
    if marks:
        count_marks(c, x, y, 10, 8, cell, size=8)


def p19_mod(c):
    y = top(c, "Lesson 3 Exit Ticket")
    y = q(c, y, "", ["Cayden's dining room floor has a rug on it. How many square tiles are",
                     "on the floor, including the tiles under the rug?"])
    rug_floor(c, MARGIN + 60, y - 14, 22, False)
    y -= 14 + 8 * 22 + 30
    frames(c, MARGIN + 30, y, ["Count across: ___      Count down: ___ rows",
                               "___ rows × ___ = ___ tiles"])
    bottom(c, 3, 19)


def p19_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Count the tiles under the rug too."])
        rug_floor(c, MARGIN + 50, y - 12, 15, True)
        fr(c, MARGIN + 260, y - 60, "8 rows × 10 = ___ tiles")
        return y - 12 - 8 * 15 - 18
    exit_simplified(c, 3, 19, lesson)


# ================================================================== LESSON 4

def wall(c, x, y, cell, marks):
    grid(c, x, y, 8, 5, cell)
    box(c, x + 2 * cell + 4, y - cell + 4, 3 * cell - 8, 2.6 * cell, "Painting", size=10)
    if marks:
        count_marks(c, x, y, 8, 5, cell, size=9)


def p25(c):
    y = top(c, "Lesson 4 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Lori wants to replace the square tiles on her wall. Tiles come in boxes of *8*.",
                     "Lori buys *6* boxes. Does she have enough to replace all of the tiles,",
                     "including the tiles under the painting? Explain."])
    wall(c, MARGIN + 60, y - 18, 26, M.simp)
    y -= 18 + 5 * 26 + 36
    if M.simp:
        frames(c, MARGIN + 30, y, ["Wall:  5 rows × 8 = ___ tiles", "Boxes:  6 × 8 = ___ tiles",
                                   "___  ○  ___      Enough?  yes  /  no"])
    else:
        frames(c, MARGIN + 30, y, ["Wall:  ___ rows × ___ = ___ tiles", "Lori buys:  ___ boxes × ___ = ___ tiles",
                                   "___  ○  ___   (write >, <, or =)", "Does she have enough? ___  Extra tiles: ___"])
    bottom(c, 4, 25)


L4_RECTS = [("A", 1, 2, 4, 3), ("C", 7, 1, 7, 2), ("E", 11, 4, 3, 1), ("B", 1, 6, 4, 5), ("D", 6, 4, 4, 7),
            ("F", 12, 7, 2, 4)]


def p27(c):
    y = top(c, "Lesson 4 Problem Set")
    y = q(c, y, "1.", ["Use a straight edge to draw a grid of equal size squares in each rectangle.",
                       "Find and label the side lengths. Then multiply to find the area."])
    cell = 19
    x = MARGIN + 80
    g = y - 6
    grid(c, x, g, 15, 12, cell, lw=0.4)
    for name, c0, r0, w_, h_ in L4_RECTS:
        rx, ry = x + c0 * cell, g - r0 * cell
        if M.simp:
            grid(c, rx, ry, w_, h_, cell, fill=TILE, lw=0.8)
            c.setLineWidth(2)
            c.rect(rx, ry - h_ * cell, w_ * cell, h_ * cell)
            c.setLineWidth(1)
            c.setFillColor(white)
            c.rect(rx + w_ * cell / 2 - 8, ry - h_ * cell / 2 - 8, 16, 16, stroke=0, fill=1)
            c.setFillColor(black)
            c.setFont("Sans-Bold", 12)
            c.drawCentredString(rx + w_ * cell / 2, ry - h_ * cell / 2 - 4, name)
        else:
            box(c, rx, ry, w_ * cell, h_ * cell, name, size=12)
    y = g - 12 * cell - 26
    order = sorted(L4_RECTS, key=lambda r: r[0])
    for k, (name, _, _, w_, h_) in enumerate(order):
        xx = MARGIN + (k % 2) * 262
        yy = y - (k // 2) * 34
        lab = "abcdef"[k]
        txt = (f"{lab}.  Area {name}:  {w_} × {h_} = ___" if M.simp else
               f"{lab}.  Area {name}:  ___ × ___ = ___")
        fr(c, xx, yy, txt, size=14 if M.simp else 13, bw=30)
    bottom(c, 4, 27)


def p28(c):
    y = top(c, "Lesson 4 Problem Set")
    y = q(c, y, "2.", ["Benjamin's bedroom floor is shown on the grid. Each □ is 1 square foot.",
                       "a. Label the side lengths.  b. Draw a grid inside.  c. Find the area."])
    cell = 14
    x = MARGIN + 40
    g = y - 8
    grid(c, x, g, 14, 12, cell, lw=0.4)
    if M.simp:
        grid(c, x + cell, g - cell, 11, 9, cell, fill=TILE, lw=0.6)
    box(c, x + cell, g - cell, 11 * cell, 9 * cell, None if M.simp else "Benjamin's Floor",
        fill=TILE if M.simp else white, size=11)
    if M.simp:
        grid(c, x + cell, g - cell, 11, 9, cell, lw=0.6)
        c.setLineWidth(2.5)
        c.rect(x + cell, g - 10 * cell, 11 * cell, 9 * cell)
        c.setLineWidth(1)
    tx = x + 14 * cell + 30
    frames(c, tx, g - 30, ["Across: 11 ft", "Down: 9 ft", "9 × 11 = ___ square feet"] if M.simp else
           ["Across: ___ ft     Down: ___ ft", "___ × ___ = ___ square feet"])
    y = g - 12 * cell - 26
    y = rule(c, y)
    y = q(c, y, "3.", ["Mrs. Young's mural needs to cover exactly *35* square feet.",
                       "Each □ is 1 square foot. Did she mark the area correctly? Explain."])
    g = y - 6
    grid(c, x, g, 8, 9, cell, lw=0.4)
    box(c, x + cell, g - cell, 6 * cell, 7 * cell, "Mural", fill=TILE if M.simp else white, size=11)
    if M.simp:
        grid(c, x + cell, g - cell, 6, 7, cell, lw=0.6)
        c.setLineWidth(2.5)
        c.rect(x + cell, g - 8 * cell, 6 * cell, 7 * cell)
        c.setLineWidth(1)
        frames(c, x + 8 * cell + 40, g - 30, ["Across: 6 ft    Down: 7 ft", "7 × 6 = ___", "Is it 35?  yes  /  no"])
    else:
        frames(c, x + 8 * cell + 40, g - 30, ["___ × ___ = ___ square feet", "Is it 35? ___  Because ___"], bw=50)
    y = g - 9 * cell - 22
    y = rule(c, y)
    y = q(c, y, "4.", ["Mila skip-counts by *fours*. Jorge skip-counts by *sixes*. Both are right."])
    if M.simp:
        frames(c, MARGIN + 26, y, ["4s: 4, 8, 12, 16, 20, 24     6s: 6, 12, 18, 24", "b.  An array of ___ (4 rows × 6)"],
               size=14)
    else:
        frames(c, MARGIN + 26, y, ["a.  4 rows of ___  or  6 rows of ___  →  ___ × ___ = ___",
                                   "b.  The array might have ___ square units."], size=13)
    bottom(c, 4, 28)


def rect_a(c, x, y, cell, simp):
    grid(c, x, y, 8, 9, cell, lw=0.5)
    if simp:
        grid(c, x + cell, y - cell, 6, 6, cell, fill=TILE)
    box(c, x + cell, y - cell, 6 * cell, 6 * cell, None if simp else "Rectangle A", fill=TILE if simp else white,
        size=12)
    if simp:
        grid(c, x + cell, y - cell, 6, 6, cell)


def p29_mod(c):
    y = top(c, "Lesson 4 Exit Ticket")
    y = q(c, y, "1.", ["Label the side lengths of Rectangle A. Draw a grid of equal size squares",
                       "inside Rectangle A. Find the total area."])
    rect_a(c, MARGIN + 50, y - 10, 24, False)
    fr(c, MARGIN + 50 + 8 * 24 + 40, y - 80, "___ × ___ = ___ square units")
    y -= 10 + 9 * 24 + 30
    y = rule(c, y)
    y = q(c, y, "2.", ["Mark makes a rectangle with *36* square *centimeter* tiles.",
                       "Gia makes a rectangle with *36* square *inch* tiles.",
                       "Whose rectangle has a bigger area? Explain."])
    c.rect(MARGIN + 60, y - CM, CM, CM)
    c.rect(MARGIN + 130, y - INCH, INCH, INCH)
    c.setFont("Sans", 10)
    c.drawString(MARGIN + 52, y - CM - 14, "1 sq cm")
    c.drawString(MARGIN + 140, y - INCH - 14, "1 sq inch")
    frames(c, MARGIN + 250, y - 20, ["___'s rectangle is bigger.", "An inch tile is ___ than a cm tile."], bw=60)
    bottom(c, 4, 29)


def p29_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Find the area of Rectangle A."])
        rect_a(c, MARGIN + 50, y - 16, 16, True)
        frames(c, MARGIN + 50 + 8 * 16 + 40, y - 40, ["Across: 6    Down: 6", "6 × 6 = ___ square units"])
        return y - 16 - 9 * 16 - 16
    exit_simplified(c, 4, 29, lesson)


# ================================================================== LESSON 5

def p33(c):
    y = top(c, "Lesson 5 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Marnie counts, \"3, 6, 9, 12, 15, 18, 21.\"   Connor counts, \"7, 14, 21.\"",
                     "They find the area of the same rectangle. Draw what it might look like.",
                     "Label the side lengths and find the area."])
    if M.simp:
        tiles_outline(c, MARGIN + 60, y - 18, 7, 3, 26)
        frames(c, MARGIN + 60 + 7 * 26 + 40, y - 40, ["3 rows of 7", "7 columns of 3", "3 × 7 = ___ square units"])
        y -= 18 + 3 * 26 + 30
    else:
        grid(c, MARGIN + 30, y - 10, 20, 6, 20, lw=0.3)
        y -= 10 + 6 * 20 + 30
        frames(c, MARGIN + 30, y, ["Marnie counts by ___ .  She says ___ numbers.",
                                   "Connor counts by ___ .  He says ___ numbers.",
                                   "Side lengths: ___ and ___       ___ × ___ = ___ square units"])
    bottom(c, 5, 33)


L5_ARR = [("a.", 5, 5), ("b.", 7, 3), ("c.", 7, 10), ("d.", 10, 7)]


def p35(c):
    y = top(c, "Lesson 5 Problem Set")
    y = q(c, y, "1.", ["Write a multiplication equation to find the area of each rectangle."])
    cell = 17
    spots = [(MARGIN + 30, y - 10), (MARGIN + 300, y - 10), (MARGIN + 30, y - 160), (MARGIN + 300, y - 160)]
    for (lab, cols, rows), (x, yy) in zip(L5_ARR, spots):
        rich_line(c, x - 24, yy - 12, [(lab, True)], 13)
        if lab == "d.":
            # bottom row + left column, like the book
            c.setLineWidth(2)
            c.rect(x, yy - rows * cell, cols * cell, rows * cell)
            c.setLineWidth(1)
            for i in range(cols):
                c.rect(x + i * cell, yy - rows * cell, cell, cell)
            for j in range(rows - 1):
                c.rect(x, yy - (j + 1) * cell, cell, cell)
            if M.simp:
                grid(c, x, yy, cols, rows, cell, lw=0.25)
        else:
            partial(c, x, yy, cols, rows, cell)
            if M.simp:
                grid(c, x, yy, cols, rows, cell, lw=0.25)
        if M.simp:
            dims(c, x, yy, cols * cell, rows * cell, top=str(cols), side=str(rows), size=12)
        txt = f"{rows} × {cols} = ___" if M.simp else "___ × ___ = ___"
        fr(c, x, yy - rows * cell - 22, txt, size=15, bw=36)
    bottom(c, 5, 35)


def p36(c):
    y = top(c, "Lesson 5 Problem Set")
    y = q(c, y, "2.", ["Eliza's bedroom array is *6* tiles by *7* tiles. Her brother's is *5* tiles by *8* tiles.",
                       "Do the bedrooms have the same area? If not, which is larger?"])
    cell = 15
    x = MARGIN + 40
    if M.simp:
        tiles_outline(c, x, y - 18, 7, 6, cell, labels=False)
        dims(c, x, y - 18, 7 * cell, 6 * cell, top="Eliza: 7", side="6", size=12)
        tiles_outline(c, x + 200, y - 18, 8, 5, cell, labels=False, fill_=HexColor("#F2F2F2"))
        dims(c, x + 200, y - 18, 8 * cell, 5 * cell, top="Brother: 8", side="5", size=12)
        y -= 18 + 6 * cell + 30
        frames(c, x, y, ["6 × 7 = ___       5 × 8 = ___", "___  ○  ___      Larger: Eliza  /  brother"])
    else:
        grid(c, x, y - 8, 22, 8, cell, lw=0.3)
        y -= 8 + 8 * cell + 28
        frames(c, x, y, ["Eliza:  ___ × ___ = ___ square tiles", "Brother:  ___ × ___ = ___ square tiles",
                         "___  ○  ___    The larger bedroom is ___"])
    y -= 100
    y = rule(c, y)
    y = q(c, y, "3.", ["Cliff lines up *6* square-inch tiles across the top of a paper and *8* tiles",
                       "down the side. What is the area of the paper?"])
    partial(c, x, y - 6, 6, 8, cell + 2, fill=TILE)
    if M.simp:
        grid(c, x, y - 6, 6, 8, cell + 2, lw=0.25)
        dims(c, x, y - 6, 6 * (cell + 2), 8 * (cell + 2), right="8 rows", size=12)
    frames(c, x + 6 * (cell + 2) + 80, y - 40, ["8 rows × 6 = ___ square inches"] if M.simp else
           ["___ rows × ___ = ___ square inches"])
    bottom(c, 5, 36)


def brownies(c, x, y, cell, simp):
    c.setLineWidth(2)
    c.rect(x, y - 5 * cell, 8 * cell, 5 * cell)
    c.setLineWidth(1)
    c.setFillColor(TILE)
    for j in range(4):
        c.rect(x, y - (j + 1) * cell, cell, cell, fill=1)
    for i in range(8):
        c.rect(x + i * cell, y - 5 * cell, cell, cell, fill=1)
    c.setFillColor(black)
    if simp:
        grid(c, x, y, 8, 5, cell, lw=0.25)
        count_marks(c, x, y, 8, 5, cell, size=9)


def p37_mod(c):
    y = top(c, "Lesson 5 Exit Ticket")
    y = q(c, y, "1.", ["The picture shows what is left of a pan of brownies cut into square pieces.",
                       "What is the area of the pan?"])
    brownies(c, MARGIN + 50, y - 10, 24, False)
    fr(c, MARGIN + 50 + 8 * 24 + 30, y - 60, "___ rows × ___ = ___ square units")
    y -= 10 + 5 * 24 + 30
    y = rule(c, y)
    y = q(c, y, "2.", ["Write a multiplication equation to show the number of square units",
                       "needed to cover this rectangle."])
    cell = 20
    x = MARGIN + 50
    c.setLineWidth(2)
    c.rect(x, y - 7 * cell, 10 * cell, 7 * cell)
    c.setLineWidth(1)
    for i in range(10):
        c.rect(x + i * cell, y - cell, cell, cell)
    for j in range(1, 7):
        c.rect(x + 9 * cell, y - (j + 1) * cell, cell, cell)
    fr(c, x + 10 * cell + 30, y - 70, "___ × ___ = ___")
    bottom(c, 5, 37)


def p37_simp(c):
    def lesson(c, y):
        y = q(c, y, "1.", ["Find the area of the brownie pan."])
        brownies(c, MARGIN + 50, y - 14, 20, True)
        fr(c, MARGIN + 50 + 8 * 20 + 40, y - 60, "5 rows × 8 = ___")
        return y - 14 - 5 * 20 - 16
    exit_simplified(c, 5, 37, lesson)


# ================================================================== LESSON 6

def p41(c):
    y = top(c, "Lesson 6 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Mario will cover his *8*-inch by *6*-inch cardboard with square inch tiles.",
                     "He has *42* tiles. How many *more* tiles does he need? Explain."])
    x = MARGIN + 60
    if M.simp:
        tiles_outline(c, x, y - 18, 8, 6, 22)
    else:
        box(c, x, y - 18, 8 * 22, 6 * 22, "cardboard", fill=TILE)
        dims(c, x, y - 18, 8 * 22, 6 * 22, top="8 in", side="6 in")
    frames(c, x + 8 * 22 + 40, y - 40, ["6 × 8 = ___ tiles", "___ − 42 = ___ more"] if M.simp else
           ["___ × ___ = ___ tiles needed", "He has ___ tiles.", "___ − ___ = ___ more tiles"])
    bottom(c, 6, 41)


def p43(c):
    y = top(c, "Lesson 6 Problem Set")
    y = q(c, y, "1.", ["Cut the grid into *2 equal* rectangles.  (Use the class grid.)"])
    y = q(c, y, "a.", ["Draw and label the side lengths of the 2 rectangles."])
    c.setStrokeColor(SOFT)
    c.rect(MARGIN + 30, y - 120, W - 2 * MARGIN - 30, 118)
    c.setStrokeColor(black)
    y -= 140
    if M.simp:
        y = frames(c, MARGIN, y, ["b.  1 rectangle:  ___ × ___ = ___", "c.  2 rectangles:  ___ + ___ = ___"])
    else:
        y = frames(c, MARGIN, y, ["b.  Area of 1 rectangle:  ___ × ___ = ___ square units",
                                  "c.  Total area of 2 rectangles:  ___ + ___ = ___ square units"])
    y = rule(c, y)
    y = q(c, y, "2.", ["Put your 2 equal rectangles *side by side* to make a new, longer rectangle."])
    y = q(c, y, "a.", ["Draw an area model of the new rectangle. Label the side lengths."])
    c.setStrokeColor(SOFT)
    c.rect(MARGIN + 30, y - 120, W - 2 * MARGIN - 30, 118)
    c.setStrokeColor(black)
    y -= 140
    frames(c, MARGIN, y, ["b.  ___ × ___ = ___  (same as  ___ + ___)"] if M.simp else
           ["b.  Total area of the longer rectangle:  ___ × ___ = ___ square units"])
    bottom(c, 6, 43)


def p44(c):
    y = top(c, "Lesson 6 Problem Set")
    y = q(c, y, "3.", ["Furaha and Rahema use square tiles to make these rectangles."])
    cell = 15
    x = MARGIN + 40
    tiles_outline(c, x, y - 18, 6, 4, cell, labels=False, fill_=TILE if M.simp else white)
    tiles_outline(c, x + 160, y - 18, 7, 4, cell, labels=False, fill_=HexColor("#F2F2F2") if M.simp else white)
    c.setFont("Sans", 11)
    c.drawString(x, y - 18 - 4 * cell - 14, "Furaha's Rectangle")
    c.drawString(x + 160, y - 18 - 4 * cell - 14, "Rahema's Rectangle")
    if M.simp:
        dims(c, x, y - 18, 6 * cell, 4 * cell, top="6", side="4", size=12)
        dims(c, x + 160, y - 18, 7 * cell, 4 * cell, top="7", size=12)
    y -= 18 + 4 * cell + 40
    if M.simp:
        y = frames(c, MARGIN, y, ["a.  4 × 6 = ___         4 × 7 = ___",
                                  "b.  New rectangle: 4 by 6 + 7 = ___",
                                  "c.  4 × 13 = ___  or  24 + 28 = ___    52?  yes / no"])
    else:
        y = frames(c, MARGIN, y, ["a.  Furaha: ___ × ___ = ___     Rahema: ___ × ___ = ___",
                                  "b.  New rectangle: ___ rows, ___ + ___ = ___ columns  (draw below)",
                                  "c.  ___ × ___ = ___   or   ___ + ___ = ___   Is Rahema right? ___"], size=13, bw=32)
        c.setStrokeColor(SOFT)
        c.rect(MARGIN + 30, y - 60, 300, 70)
        c.setStrokeColor(black)
        y -= 70
    y = rule(c, y)
    y = q(c, y, "4.", ["Kiera says she can find the area of the long rectangle by adding",
                       "the areas of Rectangles *A* and *B*. Is she right? Why or why not?"])
    bx = MARGIN + 60
    box(c, bx, y - 6, 100, 54, "Rectangle A", lw=2, size=11)
    c.setFillColor(TILE)
    c.rect(bx + 85, y - 60, 130, 54, stroke=0, fill=1)
    c.setFillColor(black)
    c.setDash(4, 3)
    c.rect(bx + 85, y - 60, 130, 54)
    c.setDash()
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(bx + 160, y - 37, "Rectangle B")
    if M.simp:
        c.setFillColor(HexColor("#888888"))
        c.rect(bx + 85, y - 60, 15, 54, stroke=0, fill=1)
        c.setFillColor(black)
        rich_line(c, bx + 76, y - 76, [("overlap", True)], 10)
    frames(c, bx + 260, y - 20, ["A and B ___ (overlap).", "Kiera is  right  /  not right."] if M.simp else
           ["Do A and B overlap? ___", "Is Kiera right? ___  Why? ___"], bw=50)
    bottom(c, 6, 44)


def lamar(c, x, y, cell, simp):
    tiles_outline(c, x, y, 6, 6, cell, labels=False, fill_=TILE if simp else white)
    tiles_outline(c, x + 6 * cell + 40, y, 3, 6, cell, labels=False, fill_=HexColor("#F2F2F2") if simp else white)
    c.setFont("Sans", 11)
    c.drawString(x, y - 6 * cell - 14, "Rectangle A")
    c.drawString(x + 6 * cell + 40, y - 6 * cell - 14, "Rectangle B")
    if simp:
        dims(c, x, y, 6 * cell, 6 * cell, top="6", side="6", size=12)
        dims(c, x + 6 * cell + 40, y, 3 * cell, 6 * cell, top="3", size=12)


def p45_mod(c):
    y = top(c, "Lesson 6 Exit Ticket")
    y = q(c, y, "", ["Lamar uses square tiles to make the 2 rectangles shown below."])
    lamar(c, MARGIN + 60, y - 22, 20, False)
    y -= 22 + 6 * 20 + 40
    y = q(c, y, "1.", ["Label the side lengths of the 2 rectangles."])
    y = q(c, y, "2.", ["Write equations to find the areas of the rectangles."])
    y = frames(c, MARGIN + 30, y - 4, ["Area of Rectangle A:  ___ × ___ = ___", "Area of Rectangle B:  ___ × ___ = ___"])
    y = q(c, y, "3.", ["Lamar pushes A next to B to make a bigger rectangle.",
                       "What is the area of the bigger rectangle? How do you know?"])
    frames(c, MARGIN + 30, y - 6, ["___ + ___ = ___ square units", "or  ___ × ___ = ___ square units"])
    bottom(c, 6, 45)


def p45_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Push A and B together. Find the total area."])
        lamar(c, MARGIN + 40, y - 20, 14, True)
        frames(c, MARGIN + 290, y - 30, ["A: 6 × 6 = 36", "B: 6 × 3 = 18", "36 + 18 = ___"])
        return y - 20 - 6 * 14 - 26
    exit_simplified(c, 6, 45, lesson)


# ================================================================== LESSON 7

def p49(c):
    y = top(c, "Lesson 7 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "", ["Anil finds the area of a *5*-inch by *17*-inch rectangle by breaking it into",
                     "2 smaller rectangles. Show one way. What is the area?"])
    u = 16
    x = MARGIN + 40
    box(c, x, y - 20, 10 * u, 5 * u, "5 × 10" if M.simp else None, fill=TILE)
    box(c, x + 10 * u, y - 20, 7 * u, 5 * u, "5 × 7" if M.simp else None, fill=HexColor("#F3F3F3"))
    dims(c, x, y - 20, 10 * u, 5 * u, top="10 in", side="5 in", size=12)
    dims(c, x + 10 * u, y - 20, 7 * u, 5 * u, top="7 in", size=12)
    brace_under(c, x, x + 17 * u, y - 20 - 5 * u - 4, "17 in", size=13)
    y -= 20 + 5 * u + 60
    frames(c, MARGIN + 30, y, ["5 × 10 = 50       5 × 7 = ___", "50 + ___ = ___ square inches"] if M.simp else
           ["5 × ___ = ___       5 × ___ = ___", "___ + ___ = ___ square inches"])
    bottom(c, 7, 49)


L7_FIGS = {"Figure 1": [("A", 1, 1, 6, 3), ("B", 1, 4, 3, 3)], "Figure 2": [("C", 11, 2, 9, 2), ("D", 13, 4, 5, 3)],
           "Figure 3": [("E", 5, 8, 3, 3), ("F", 1, 11, 7, 3)], "Figure 4": [("G", 12, 10, 7, 7), ("H", 19, 15, 3, 2)]}
L7_TAGS = {"Figure 1": (1, 0), "Figure 2": (11, 1), "Figure 3": (1, 10), "Figure 4": (12, 9)}


def p51(c):
    y = top(c, "Lesson 7 Problem Set")
    y = q(c, y, "1.", ["Each figure is made of *2* rectangles. Find the total area of each figure."])
    cell = 19
    x = MARGIN + 40
    g = y - 4
    grid(c, x, g, 22, 18, cell, lw=0.35)
    for fig, recs in L7_FIGS.items():
        for name, c0, r0, w_, h_ in recs:
            rx, ry = x + c0 * cell, g - r0 * cell
            grid(c, rx, ry, w_, h_, cell, fill=DARK_TILE if name in "ACEG" else TILE, lw=0.35)
            c.setFont("Sans-Bold", 11)
            lab = f"{name}: {w_} × {h_}" if M.simp else name
            c.setFillColor(white)
            tw = c.stringWidth(lab, "Sans-Bold", 11)
            c.rect(rx + w_ * cell / 2 - tw / 2 - 2, ry - h_ * cell / 2 - 6, tw + 4, 14, stroke=0, fill=1)
            c.setFillColor(black)
            c.drawCentredString(rx + w_ * cell / 2, ry - h_ * cell / 2 - 3, lab)
        tc, tr = L7_TAGS[fig]
        c.setFont("Sans-Bold", 11)
        c.drawString(x + tc * cell + 2, g - tr * cell - 14, fig)
    y = g - 18 * cell - 24
    rows = (["Figure 1:  18 + 9 = ___", "Figure 2:  18 + 15 = ___", "Figure 3:  9 + 21 = ___", "Figure 4:  49 + 6 = ___"]
            if M.simp else
            ["Figure 1:  A + B:  18 + ___ = ___ sq units", "Figure 2:  C + D:  ___ + ___ = ___ sq units",
             "Figure 3:  E + F:  ___ + ___ = ___ sq units", "Figure 4:  G + H:  ___ + ___ = ___ sq units"])
    for k, r in enumerate(rows):
        if M.simp:
            fr(c, MARGIN + (k % 2) * 262, y - (k // 2) * 30, r, size=15, bw=36)
        else:
            fr(c, MARGIN, y - k * 26, r, size=13, bw=34)
    bottom(c, 7, 51)


def p52(c):
    y = top(c, "Lesson 7 Problem Set")
    y = q(c, y, "2.", ["A small rectangle is cut out of a bigger rectangle. Find the shaded area."])
    u = 14
    x = MARGIN + 60
    base = y - 20 - 10 * u
    poly(c, [(0, 0), (3, 0), (3, 4), (6, 4), (6, 0), (9, 0), (9, 10), (0, 10)], x, base, u)
    dashed(c, x + 3 * u, base, x + 6 * u, base)
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(x + 4.5 * u, base + 10 * u + 5, "9 cm")
    c.drawRightString(x - 5, base + 5 * u, "10 cm")
    c.drawCentredString(x + 4.5 * u, base + 4 * u + 4, "3 cm")
    c.drawString(x + 6 * u + 3, base + 1.5 * u, "4 cm")
    rows = (["Big: 9 × 10 = 90", "Small: 3 × 4 = 12", "90 − 12 = ___ sq cm"] if M.simp else
            ["Big: ___ × ___ = ___", "Small: ___ × ___ = ___", "___ − ___ = ___ square centimeters"])
    frames(c, x + 9 * u + 50, y - 40, rows)
    y = base - 26
    y = rule(c, y)
    y = q(c, y, "3.", ["A small rectangle is cut out of a big rectangle."])
    base = y - 30 - 7 * u
    poly(c, [(0, 0), (9, 0), (9, 3), (4, 3), (4, 7), (0, 7)], x, base, u)
    dashed(c, x + 4 * u, base + 7 * u, x + 9 * u, base + 7 * u)
    dashed(c, x + 9 * u, base + 7 * u, x + 9 * u, base + 3 * u)
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(x + 2 * u, base + 7 * u + 5, "4 cm")
    c.drawCentredString(x + 6.5 * u, base + 7 * u + 5, "5 cm" if M.simp else "___ cm")
    c.drawString(x + 9 * u + 4, base + 5 * u, "4 cm" if M.simp else "___ cm")
    c.drawRightString(x - 5, base + 3.5 * u, "7 cm")
    c.drawString(x + 9 * u + 4, base + 1.5 * u - 4, "3 cm")
    c.drawCentredString(x + 4.5 * u, base - 14, "9 cm")
    rows = (["a. 9 − 4 = 5     7 − 3 = 4", "b. Big: 9 × 7 = ___", "c. Small: 5 × 4 = ___", "d. ___ − ___ = ___ sq cm"]
            if M.simp else
            ["a. Label: 9 − 4 = ___ cm,  7 − 3 = ___ cm", "b. Big: ___ cm × ___ cm = ___ sq cm",
             "c. Small: ___ cm × ___ cm = ___ sq cm", "d. Shaded: ___ − ___ = ___ sq cm"])
    frames(c, x + 9 * u + 50, y - 20, rows, size=13 if not M.simp else 15, bw=30)
    bottom(c, 7, 52)


def et7(c, x, y, cell, simp):
    grid(c, x, y, 11, 11, cell, lw=0.4)
    for name, c0, r0, w_, h_, col in (("A", 1, 1, 8, 4, DARK_TILE), ("B", 5, 5, 4, 5, TILE)):
        grid(c, x + c0 * cell, y - r0 * cell, w_, h_, cell, fill=col, lw=0.4)
        lab = f"{name}: {h_} × {w_}" if simp else name
        c.setFont("Sans-Bold", 11)
        c.drawCentredString(x + (c0 + w_ / 2) * cell, y - (r0 + h_ / 2) * cell - 4, lab)
    dashed(c, x + 5 * cell, y - 5 * cell, x + 9 * cell, y - 5 * cell, lw=2)


def p53_mod(c):
    y = top(c, "Lesson 7 Exit Ticket")
    y = q(c, y, "", ["The figure is made up of *2* rectangles. Find the total area of the figure."])
    et7(c, MARGIN + 60, y - 10, 24, False)
    y -= 10 + 11 * 24 + 34
    frames(c, MARGIN + 30, y, ["Area of A:  ___ × ___ = ___      Area of B:  ___ × ___ = ___",
                               "A + B:  ___ sq units + ___ sq units = ___ sq units"], size=13, bw=34)
    bottom(c, 7, 53)


def p53_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Find the total area: A + B."])
        et7(c, MARGIN + 40, y - 6, 14, True)
        frames(c, MARGIN + 250, y - 30, ["A: 4 × 8 = 32", "B: 5 × 4 = 20", "32 + 20 = ___"])
        return y - 6 - 11 * 14 - 14
    exit_simplified(c, 7, 53, lesson)


# ================================================================== LESSON 8

def app8(c, x, y, cell, simp):
    for i in range(5):
        for j in range(4):
            if i >= 3 and j <= 1:
                continue
            c.setFillColor(DARK_TILE if j <= 1 else TILE)
            c.rect(x + i * cell, y - (j + 1) * cell, cell, cell, fill=1)
    c.setFillColor(black)
    c.setDash(4, 3)
    c.rect(x + 3 * cell, y - 2 * cell, 2 * cell, 2 * cell)
    c.setDash()


def p57(c):
    y = top(c, "Lesson 8 Application Problem")
    y = rwd(c, y)
    y = q(c, y, "a.", ["Break apart the shaded figure into *2* rectangles. Add to find the area."])
    cell = 30
    x = MARGIN + 60
    app8(c, x, y - 10, cell, M.simp)
    if M.simp:
        c.setFont("Sans-Bold", 12)
        c.drawCentredString(x + 1.5 * cell, y - 10 - cell - 4, "2 × 3")
        c.drawCentredString(x + 2.5 * cell, y - 10 - 3 * cell - 4, "2 × 5")
    frames(c, x + 5 * cell + 40, y - 30, ["Top: 2 × 3 = 6", "Bottom: 2 × 5 = ___", "6 + ___ = ___"] if M.simp else
           ["Top: ___ × ___ = ___", "Bottom: ___ × ___ = ___", "___ + ___ = ___ square units"])
    y -= 10 + 4 * cell + 40
    y = rule(c, y)
    y = q(c, y, "b.", ["Subtract the unshaded rectangle from the large rectangle to check part (a)."])
    frames(c, MARGIN + 30, y - 4, ["Large: 4 × 5 = 20     Unshaded: 2 × 2 = 4", "20 − 4 = ___   Same as (a)?  yes / no"]
           if M.simp else ["Large: ___ × ___ = ___      Unshaded: ___ × ___ = ___",
                           "___ − ___ = ___      Does it match part (a)? ___"])
    bottom(c, 8, 57)


def p59(c):
    y = top(c, "Lesson 8 Problem Set")
    y = q(c, y, "1.", ["Find the area of each figure. All figures are made up of rectangles."])
    u = 26
    x = MARGIN + 70
    rich_line(c, MARGIN + 10, y - 10, [("a.", True)], 13)
    base = y - 24 - 5 * u
    poly(c, [(2, 0), (5, 0), (5, 3), (5, 5), (0, 5), (0, 3), (2, 3)], x, base, u)
    dashed(c, x + 2 * u, base + 3 * u, x + 5 * u, base + 3 * u)
    c.setFont("Sans-Bold", 11)
    c.drawRightString(x - 4, base + 4 * u - 4, "2 cm")
    c.drawString(x + 5 * u + 4, base + 1.5 * u - 4, "3 cm")
    c.drawCentredString(x + u, base + 3 * u - 14, "2 cm")
    c.drawCentredString(x + 3.5 * u, base - 14, "3 cm")
    if M.simp:
        c.drawCentredString(x + 2.5 * u, base + 4 * u - 4, "2 × 5")
        c.drawCentredString(x + 3.5 * u, base + 1.5 * u - 4, "3 × 3")
    frames(c, x + 5 * u + 60, y - 30, ["Top: 2 × 5 = 10", "Bottom: 3 × 3 = ___", "10 + ___ = ___ sq cm"] if M.simp else
           ["Top: ___ × ___ = ___", "Bottom: ___ × ___ = ___", "___ + ___ = ___ sq cm"])
    y = base - 30
    y = rule(c, y)
    rich_line(c, MARGIN + 10, y - 6, [("b.", True)], 13)
    u = 24
    base = y - 20 - 4 * u
    poly(c, [(0, 0), (3, 0), (3, 1), (2, 1), (2, 3), (3, 3), (3, 4), (0, 4)], x, base, u)
    dashed(c, x + 3 * u, base + u, x + 3 * u, base + 3 * u)
    c.setFont("Sans-Bold", 11)
    c.drawRightString(x - 4, base + 2 * u - 4, "4 m")
    c.drawString(x + 3 * u + 4, base + 3.4 * u - 4, "1 m")
    c.drawString(x + 3 * u + 4, base + 0.4 * u - 4, "1 m")
    c.drawCentredString(x + u, base - 14, "2 m")
    c.drawCentredString(x + 2.5 * u, base - 14, "1 m")
    frames(c, x + 3 * u + 90, y - 30, ["Whole: 3 × 4 = 12", "Cut out: 1 × 2 = 2", "12 − 2 = ___ sq m"] if M.simp else
           ["Whole: ___ × ___ = ___", "Cut out: ___ × ___ = ___", "___ − ___ = ___ sq m"])
    y = base - 30
    y = rule(c, y)
    y = q(c, y, "2.", ["A small rectangle is inside a big rectangle. Find the area of the shaded part."])
    u = 24
    base = y - 14 - 5 * u
    box(c, x, base + 5 * u, 6 * u, 5 * u, fill=TILE)
    box(c, x + 2 * u, base + 4 * u, 3 * u, 2 * u, "3 × 2" if M.simp else None)
    c.setFont("Sans-Bold", 11)
    c.drawRightString(x - 4, base + 2.5 * u, "5 m")
    c.drawCentredString(x + 3 * u, base - 14, "6 m")
    c.drawString(x + 3.5 * u, base + 4.3 * u, "1 m")
    c.drawString(x + 3.5 * u, base + 0.8 * u, "2 m")
    c.drawCentredString(x + u, base + 3 * u + 3, "2 m")
    c.drawCentredString(x + 5.5 * u, base + 3 * u + 3, "1 m")
    frames(c, x + 6 * u + 50, y - 30, ["Big: 6 × 5 = 30", "Small: 3 × 2 = ___", "30 − ___ = ___ sq m"] if M.simp else
           ["Big: ___ × ___ = ___", "Small: (6 − 2 − 1) × (5 − 1 − 2)", "___ × ___ = ___", "___ − ___ = ___ sq m"])
    bottom(c, 8, 59)


def p60(c):
    y = top(c, "Lesson 8 Problem Set")
    y = q(c, y, "3.", ["A paper rectangle is *6* inches by *8* inches. A *3*-inch square is cut out.",
                       "What is the area of the paper that is left?"])
    u = 18
    x = MARGIN + 60
    box(c, x, y - 10, 6 * u, 8 * u, fill=TILE)
    c.setDash(4, 3)
    box(c, x + 3 * u, y - 10, 3 * u, 3 * u, "cut" if M.simp else None)
    c.setDash()
    dims(c, x, y - 10, 6 * u, 8 * u, top="6 in", side="8 in", size=12)
    frames(c, x + 6 * u + 50, y - 40, ["Paper: 6 × 8 = 48", "Square: 3 × 3 = ___", "48 − ___ = ___ sq in"] if M.simp else
           ["Paper: ___ × ___ = ___", "Square: ___ × ___ = ___", "___ − ___ = ___ square inches"])
    y -= 10 + 8 * u + 30
    y = rule(c, y)
    y = q(c, y, "4.", ["Tila and Evan each have a *6* cm by *9* cm paper. Tila cuts out *3* cm by *4* cm.",
                       "Evan cuts out *2* cm by *6* cm. Tila says she has more left. Evan says",
                       "they have the same. Who is correct?"])
    u = 15
    for k, (who, cw, ch) in enumerate((("Tila", 3, 4), ("Evan", 2, 6))):
        bx = x + k * 240
        rich_line(c, bx, y - 6, [(who, True)], 13)
        box(c, bx, y - 14, 9 * u, 6 * u, fill=TILE)
        c.setDash(4, 3)
        box(c, bx + 9 * u - cw * u, y - 14, cw * u, ch * u, f"{cw}×{ch}" if M.simp else None, size=10)
        c.setDash()
        dims(c, bx, y - 14, 9 * u, 6 * u, bottom="9 cm", side="6", size=11)
    y -= 14 + 6 * u + 44
    rows = (["Tila: 54 − 12 = ___       Evan: 54 − 12 = ___", "Same?  yes / no     ___ is correct."] if M.simp else
            ["Paper: ___ × ___ = ___ sq cm", "Tila:  ___ − (___ × ___) = ___      Evan:  ___ − (___ × ___) = ___",
             "___ is correct because ___"])
    frames(c, MARGIN + 20, y, rows, size=13 if not M.simp else 15, bw=30)
    bottom(c, 8, 60)


def mai(c, x, y, cell, simp):
    tiles_outline(c, x, y, 8, 6, cell, labels=simp, fill_=white)
    grid(c, x, y, 4, 4, cell, fill=DARK_TILE)
    c.setLineWidth(2)
    c.rect(x, y - 6 * cell, 8 * cell, 6 * cell)
    c.setLineWidth(1)


def p61_mod(c):
    y = top(c, "Lesson 8 Exit Ticket")
    y = q(c, y, "", ["Mai draws an *8* cm by *6* cm rectangle. She shades a square with a side",
                     "length of *4* cm inside it. What area of the rectangle is left unshaded?"])
    grid(c, MARGIN + 60, y - 10, 12, 9, 24, lw=0.3)
    y -= 10 + 9 * 24 + 30
    frames(c, MARGIN + 30, y, ["Rectangle:  ___ × ___ = ___ sq cm", "Shaded square:  ___ × ___ = ___ sq cm",
                               "Unshaded:  ___ − ___ = ___ sq cm"])
    bottom(c, 8, 61)


def p61_simp(c):
    def lesson(c, y):
        y = q(c, y, "", ["Find the area that is *not* shaded."])
        mai(c, MARGIN + 50, y - 16, 16, True)
        frames(c, MARGIN + 250, y - 30, ["8 × 6 = 48", "4 × 4 = 16", "48 − 16 = ___ sq cm"])
        return y - 16 - 6 * 16 - 16
    exit_simplified(c, 8, 61, lesson)


# ================================================================== build

PAGES = [p3, p5, p6, (p7_mod, p7_simp), p9, p11, p12, (p13_mod, p13_simp), p15, p17, p18, (p19_mod, p19_simp),
         p25, p27, p28, (p29_mod, p29_simp), p33, p35, p36, (p37_mod, p37_simp), p41, p43, p44, (p45_mod, p45_simp),
         p49, p51, p52, (p53_mod, p53_simp), p57, p59, p60, (p61_mod, p61_simp)]


def build(simp, out):
    M.simp = simp
    c = canvas.Canvas(out, pagesize=letter)
    c.setTitle(f"Grade 3 Module 4 Lessons 1-8 – {'Simplified' if simp else 'Modified'}")
    for p in PAGES:
        f = (p[1] if simp else p[0]) if isinstance(p, tuple) else p
        f(c)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    build(False, "G3_M4_L1-8_Modified.pdf")
    build(True, "G3_M4_L1-8_Simplified.pdf")
