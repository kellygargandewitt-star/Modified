"""Area pictures for Module 4 (Multiplication and Area): tile grids, partial arrays, labeled rectangles."""
from reportlab.lib.colors import HexColor, black, white

TILE = HexColor("#E3E3E3")
DARK_TILE = HexColor("#BDBDBD")


def grid(c, x, y, cols, rows, cell, fill=None, lw=0.8):
    """Full grid of unit squares, top-left corner at (x, y)."""
    if fill is not None:
        c.setFillColor(fill)
        c.rect(x, y - rows * cell, cols * cell, rows * cell, stroke=0, fill=1)
        c.setFillColor(black)
    c.setLineWidth(lw)
    for i in range(cols + 1):
        c.line(x + i * cell, y, x + i * cell, y - rows * cell)
    for j in range(rows + 1):
        c.line(x, y - j * cell, x + cols * cell, y - j * cell)
    c.setLineWidth(1)
    return y - rows * cell


def box(c, x, y, w, h, label=None, fill=white, lw=2, size=13):
    """Plain rectangle (top-left at x, y) with a centered label."""
    c.setFillColor(fill)
    c.setLineWidth(lw)
    c.rect(x, y - h, w, h, stroke=1, fill=1)
    c.setLineWidth(1)
    c.setFillColor(black)
    if label:
        c.setFont("Sans-Bold", size)
        c.drawCentredString(x + w / 2, y - h / 2 - size / 3, label)


def partial(c, x, y, cols, rows, cell, fill=None):
    """Rectangle with only the top row and the left column of tiles drawn."""
    if fill is not None:
        c.setFillColor(fill)
        c.rect(x, y - cell, cols * cell, cell, stroke=0, fill=1)
        c.rect(x, y - rows * cell, cell, rows * cell, stroke=0, fill=1)
        c.setFillColor(black)
    for i in range(cols):
        c.rect(x + i * cell, y - cell, cell, cell)
    for j in range(1, rows):
        c.rect(x, y - (j + 1) * cell, cell, cell)
    c.setLineWidth(2)
    c.rect(x, y - rows * cell, cols * cell, rows * cell)
    c.setLineWidth(1)
    return y - rows * cell


def dims(c, x, y, w, h, top=None, side=None, size=13, bottom=None, right=None):
    """Side-length labels around a rectangle whose top-left is (x, y)."""
    c.setFont("Sans-Bold", size)
    if top:
        c.drawCentredString(x + w / 2, y + 6, top)
    if bottom:
        c.drawCentredString(x + w / 2, y - h - size - 4, bottom)
    if side:
        c.drawRightString(x - 6, y - h / 2 - size / 3, side)
    if right:
        c.drawString(x + w + 6, y - h / 2 - size / 3, right)


def count_marks(c, x, y, cols, rows, cell, size=9):
    """Small numbers 1, 2, 3... along the top and down the left side (outside the grid)."""
    c.setFont("Sans", size)
    for i in range(cols):
        c.drawCentredString(x + i * cell + cell / 2, y + 4, str(i + 1))
    for j in range(rows):
        c.drawRightString(x - 4, y - j * cell - cell / 2 - size / 3, str(j + 1))


def poly(c, pts, x, y, unit, fill=TILE, lw=2):
    """Polygon from unit coordinates (origin bottom-left at x, y)."""
    p = c.beginPath()
    p.moveTo(x + pts[0][0] * unit, y + pts[0][1] * unit)
    for a, b in pts[1:]:
        p.lineTo(x + a * unit, y + b * unit)
    p.close()
    c.setFillColor(fill)
    c.setLineWidth(lw)
    c.drawPath(p, stroke=1, fill=1)
    c.setLineWidth(1)
    c.setFillColor(black)


def dashed(c, x0, y0, x1, y1, lw=1.5):
    c.setDash(5, 4)
    c.setLineWidth(lw)
    c.line(x0, y0, x1, y1)
    c.setDash()
    c.setLineWidth(1)
