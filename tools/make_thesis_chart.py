"""Draws the bachelor's thesis chart: generations needed on ten logarithmic functions.

Usage: python3 tools/make_thesis_chart.py static/images/chart-log-generations.svg
The numbers are Table 6.5 of the thesis (base of the logarithm, GP generations, NN generations).
"""
import sys

ROWS = [("0.2", 24, 125), ("0.5", 22, 257), ("12", 30, 186), ("0.175", 19, 129), ("50", 27, 116),
        ("0.016", 12, 206), ("0.01", 33, 176), ("2", 18, 45), ("10", 14, 115), ("200", 22, 219)]
W, ROW_H, LEFT, RIGHT, TOP = 640, 34, 132, 28, 64
BG, FRAME, GRID, TEXT, MUTED, GP, NN = "#12171f", "#2c3642", "#27303b", "#e8ecea", "#9aa5b0", "#3987e5", "#d95926"
XMAX = 260


def main(out):
    rows = sorted(ROWS, key=lambda r: -r[2])
    H = TOP + ROW_H * len(rows) + 46
    x = lambda v: LEFT + (W - LEFT - RIGHT) * v / XMAX
    font = 'font-family="Archivo, Helvetica, Arial, sans-serif"'
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Chart: on ten logarithmic functions genetic programming needed 12 to 33 generations, the neural network 45 to 257">',
         f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="{BG}" stroke="{FRAME}"/>',
         f'<circle cx="{LEFT + 6}" cy="30" r="6" fill="{GP}"/><text x="{LEFT + 20}" y="35" {font} font-size="15" fill="{TEXT}">genetic programming</text>',
         f'<circle cx="{LEFT + 196}" cy="30" r="6" fill="{NN}"/><text x="{LEFT + 210}" y="35" {font} font-size="15" fill="{TEXT}">neural network</text>']
    base = TOP + ROW_H * len(rows)
    for v in range(0, XMAX, 50):
        p.append(f'<line x1="{x(v):.1f}" y1="{TOP - 8}" x2="{x(v):.1f}" y2="{base}" stroke="{GRID}"/>'
                 f'<text x="{x(v):.1f}" y="{base + 20}" {font} font-size="13" fill="{MUTED}" text-anchor="middle">{v}</text>')
    p.append(f'<text x="{x(XMAX / 2):.1f}" y="{base + 40}" {font} font-size="13" fill="{MUTED}" text-anchor="middle">generations until the error target was reached</text>')
    for i, (name, gp, nn) in enumerate(rows):
        y = TOP + ROW_H * i + ROW_H / 2
        p.append(f'<text x="{LEFT - 14}" y="{y + 5}" {font} font-size="14" fill="{TEXT}" text-anchor="end">log base {name}</text>'
                 f'<line x1="{x(gp):.1f}" y1="{y}" x2="{x(nn):.1f}" y2="{y}" stroke="{MUTED}" stroke-width="2" opacity="0.55"/>'
                 f'<circle cx="{x(gp):.1f}" cy="{y}" r="6.5" fill="{GP}" stroke="{BG}" stroke-width="2"/>'
                 f'<circle cx="{x(nn):.1f}" cy="{y}" r="6.5" fill="{NN}" stroke="{BG}" stroke-width="2"/>')
    p.append("</svg>")
    with open(out, "w") as fh:
        fh.write("".join(p))


if __name__ == "__main__":
    main(sys.argv[1])
