"""Redraws two thesis results in the site's style: true curve, recovered curve, data.

Usage: python3 tools/make_plots.py path/to/implicit-sr/data static/images
Needs numpy and matplotlib (only for tracing the zero contours).
"""
import csv, json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W, H, PAD = 640, 460, 18
BG, FRAME, DATA, TRUE, FOUND, TEXT = "#12171f", "#2c3642", "#77828d", "#dfe5e9", "#ff5464", "#c9d1d8"


def contour_paths(f, box, to_px, n=700):
    x0, x1, y0, y1 = box
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n))
    with np.errstate(all="ignore"):
        cs = plt.contour(X, Y, f(X, Y), levels=[0])
    out = []
    for seg in cs.allsegs[0]:
        if len(seg) > 1:
            out.append(" ".join(f"{'M' if i == 0 else 'L'}{px:.1f} {py:.1f}"
                                for i, (px, py) in enumerate(to_px(sx, sy) for sx, sy in seg[::2])))
    plt.close("all")
    return " ".join(out)


def draw(out, points, box, true_f, found_f, label, legend_x=20):
    x0, x1, y0, y1 = box
    s = min((W - 2 * PAD) / (x1 - x0), (H - 2 * PAD) / (y1 - y0))
    ox, oy = (W - s * (x1 - x0)) / 2, (H - s * (y1 - y0)) / 2

    def to_px(x, y):
        return ox + (x - x0) * s, H - oy - (y - y0) * s

    dots = "".join(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2"/>'
                   for px, py in (to_px(x, y) for x, y in points if x0 <= x <= x1 and y0 <= y <= y1))
    font = 'font-family="Archivo, Helvetica, Arial, sans-serif" font-size="15"'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
           f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="{BG}" stroke="{FRAME}"/>'
           f'<g fill="{DATA}">{dots}</g>'
           f'<path d="{contour_paths(true_f, box, to_px)}" fill="none" stroke="{TRUE}" stroke-width="2"/>'
           f'<path d="{contour_paths(found_f, box, to_px)}" fill="none" stroke="{FOUND}" stroke-width="3" stroke-linecap="round"/>'
           f'<line x1="{legend_x}" y1="26" x2="{legend_x + 32}" y2="26" stroke="{TRUE}" stroke-width="2"/><text x="{legend_x + 42}" y="31" {font} fill="{TEXT}">true curve</text>'
           f'<line x1="{legend_x}" y1="50" x2="{legend_x + 32}" y2="50" stroke="{FOUND}" stroke-width="3"/><text x="{legend_x + 42}" y="55" {font} fill="{TEXT}">recovered curve</text>'
           f'</svg>')
    with open(out, "w") as fh:
        fh.write(svg)
    print("wrote", out)


def load_points(path):
    with open(path) as fh:
        return [(float(r["x"]), float(r["y"])) for r in csv.DictReader(fh)]


def main(data_dir, out_dir):
    # Operon on the folium, field mode: R² = 0.999986, and the loop is missed.
    eq = json.load(open(f"{data_dir}/results/operon_folium_field.json"))["equation_str"]
    operon = lambda X1, X2: eval(eq, {"__builtins__": {}}, {"X1": X1, "X2": X2})
    draw(f"{out_dir}/plot-gap-folium.svg", load_points(f"{data_dir}/synthetic/folium.csv"),
         (-2.2, 3.0, -1.2, 2.5), lambda x, y: x**3 + y**3 - 3 * x * y, operon,
         "Operon on the folium: the recovered curve follows the long arm but cuts through the loop")
    # CGP on the hyperbola, implicit mode: recovered exactly.
    draw(f"{out_dir}/plot-cgp-hyperbola.svg", load_points(f"{data_dir}/synthetic/hyperbola.csv"),
         (-4.6, 4.6, -3.3, 3.3), lambda x, y: x**2 - y**2 - 1,
         lambda x, y: (y + x) * (y - x) + 0.9942452772,
         "CGP on the hyperbola: the recovered curve lies on the true curve", legend_x=245)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
