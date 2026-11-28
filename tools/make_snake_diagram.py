"""Draws the diagram of what an AI snake sees: seven rays from its head.

Usage: python3 tools/make_snake_diagram.py static/images/snake-vision.svg
The ray directions match SnakeAIBase::calculateDirections for a snake heading up:
every neighbouring direction except straight back into its own body.
"""
import sys

N, C = 11, 40                      # cells per side, cell size in px
W = N * C
HEAD = (5, 6)
BODY = [(5, 7), (5, 8), (5, 9)]
OTHER = [(6, 6), (7, 6), (8, 6), (8, 5)]   # another snake, right next to the head
APPLE = (5, 2)
RAYS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]
BG, GRID, MINE, THEIRS, RAY, HIT = "#12171f", "#232c37", "#3ddc52", "#ff5464", "#8a96a3", "#ffd166"


def centre(cell):
    return cell[0] * C + C / 2, cell[1] * C + C / 2


def cell_rect(cell, fill):
    return f'<rect x="{cell[0] * C + 3}" y="{cell[1] * C + 3}" width="{C - 6}" height="{C - 6}" rx="4" fill="{fill}"/>'


def main(out):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" role="img" '
             f'aria-label="Diagram: seven rays leave the snake\'s head, one reaches an apple and one reaches another snake in the next cell">',
             f'<rect width="{W}" height="{W}" fill="{BG}" stroke="{GRID}"/>']
    for i in range(1, N):
        parts.append(f'<path d="M{i * C} 0V{W}M0 {i * C}H{W}" stroke="{GRID}" stroke-width="1"/>')
    blocked = set(BODY) | set(OTHER)
    hx, hy = centre(HEAD)
    for dx, dy in RAYS:
        x, y = HEAD
        hit = None
        while True:
            x, y = x + dx, y + dy
            if not (0 <= x < N and 0 <= y < N):
                x, y = x - dx, y - dy
                break
            if (x, y) == APPLE or (x, y) in blocked:
                hit = (x, y)
                break
        ex, ey = centre((x, y))
        strong = hit is not None
        parts.append(f'<line x1="{hx}" y1="{hy}" x2="{ex}" y2="{ey}" stroke="{HIT if strong else RAY}" '
                     f'stroke-width="{2.5 if strong else 1.5}" stroke-dasharray="{"0" if strong else "5 6"}"/>')
    for cell in BODY:
        parts.append(cell_rect(cell, MINE))
    for cell in OTHER:
        parts.append(cell_rect(cell, THEIRS))
    parts.append(cell_rect(HEAD, MINE))
    parts.append(f'<circle cx="{hx - 7}" cy="{hy - 6}" r="3" fill="{BG}"/><circle cx="{hx + 7}" cy="{hy - 6}" r="3" fill="{BG}"/>')
    ax, ay = centre(APPLE)
    parts.append(f'<circle cx="{ax}" cy="{ay}" r="11" fill="{THEIRS}"/><path d="M{ax} {ay - 11}q4 -8 9 -6" stroke="{MINE}" stroke-width="2.5" fill="none"/>')
    parts.append("</svg>")
    with open(out, "w") as fh:
        fh.write("".join(parts))


if __name__ == "__main__":
    main(sys.argv[1])
