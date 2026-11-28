"""Draws the small curve plots on the home page from the thesis datasets.

Usage: python3 tools/make_figures.py path/to/implicit-sr/data/synthetic static/images
Needs numpy and matplotlib (only for tracing the zero contour).
"""
import csv, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# name -> (recovered F(x, y) from the CGP run, label shown under the plot)
CURVES = {
    "circle": (lambda x, y: y * y + x * x - 3.994391479, "x² + y² = 3.994"),
    "hyperbola": (lambda x, y: (y + x) * (y - x) + 0.9942452772, "(y + x)(y − x) = −0.994"),
    "rational": (lambda x, y: x * y - 1.00936245, "xy = 1.009"),
    "trig": (lambda x, y: np.sin(x) + np.cos(y) - 0.9993042011, "sin x + cos y = 0.999"),
    "poly-mixed": (lambda x, y: (y + x) * y * x - 6.001360268, "(y + x)yx = 6.001"),
}
SIZE, PAD, LABEL_H = 240, 14, 40
INK, DATA, CURVE = "#e8ecea", "#77828d", "#ff5464"


def main(data_dir, out_dir):
    for name, (f, label) in CURVES.items():
        with open(f"{data_dir}/{name.replace('-', '_')}.csv") as fh:
            pts = np.array([[float(r["x"]), float(r["y"])] for r in csv.DictReader(fh)])
        lo, hi = pts.min(axis=0), pts.max(axis=0)
        mid, half = (lo + hi) / 2, (hi - lo).max() / 2 * 1.08
        x0, y0 = mid[0] - half, mid[1] - half

        def to_px(x, y):
            s = (SIZE - 2 * PAD) / (2 * half)
            return PAD + (x - x0) * s, SIZE - PAD - (y - y0) * s

        gx = np.linspace(x0, x0 + 2 * half, 500)
        gy = np.linspace(y0, y0 + 2 * half, 500)
        X, Y = np.meshgrid(gx, gy)
        with np.errstate(all="ignore"):
            cs = plt.contour(X, Y, f(X, Y), levels=[0])
        paths = []
        for seg in cs.allsegs[0]:
            if len(seg) < 2:
                continue
            d = " ".join(
                f"{'M' if i == 0 else 'L'}{px:.1f} {py:.1f}"
                for i, (px, py) in enumerate(to_px(sx, sy) for sx, sy in seg[::3])
            )
            paths.append(d)
        plt.close("all")

        dots = "".join(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.7"/>'
            for px, py in (to_px(x, y) for x, y in pts[::3])
        )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE + LABEL_H}" '
            f'role="img" aria-label="{name} curve: {label}">'
            f'<rect x="0.5" y="0.5" width="{SIZE - 1}" height="{SIZE - 1}" fill="none" stroke="#2c3642"/>'
            f'<g fill="{DATA}">{dots}</g>'
            f'<path d="{" ".join(paths)}" fill="none" stroke="{CURVE}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="0" y="{SIZE + 29}" font-family="STIX Two Text, Cambria, Georgia, serif" '
            f'font-style="italic" font-size="21" fill="{INK}">{label}</text>'
            f"</svg>"
        )
        with open(f"{out_dir}/curve-{name}.svg", "w") as fh:
            fh.write(svg)
        print("wrote", name)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
