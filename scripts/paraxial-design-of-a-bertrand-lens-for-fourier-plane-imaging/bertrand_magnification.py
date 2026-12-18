# /// script
# dependencies = ["matplotlib", "numpy"]
# ///
"""Plot Fourier plane image size relative to the camera chip vs. z_p.

Run with: uv run <this file>

The image diameter is |M| D, where D = 2 NA f_OBJ is the Fourier plane diameter
and, after substituting z_o = f_TL^2 / z_p into the total magnification,

    M = (f_B / f_TL) z_p / (z_B - z_p)

Distances are in mm; z_p and z_B are negative to the left of the image plane.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FOCAL_LENGTHS = {50: "#257de0", 75: "#f47230"}  # f_B: line color
Z_B = {0: "-", -50: ":"}  # image plane to front focal plane of f_B: line style
F_TL = 165  # tube lens focal length
OBJ_MAG, OBJ_NA = 63, 1.4  # objective
CHIP_SIZE = 3040 * 1.55e-3  # short side of the Pi HQ camera's Sony IMX477
OUTPUT = Path(__file__).resolve().parents[2] / "images/bertrand-lens-magnification.png"

fourier_diameter = 2 * OBJ_NA * F_TL / OBJ_MAG
z_p = np.linspace(-2000, -165, 1000)  # virtual intermediate Fourier plane


def magnification(z_p, f_B, z_B):
    return f_B / F_TL * z_p / (z_B - z_p)


fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
for f_B, color in FOCAL_LENGTHS.items():
    for z_B, style in Z_B.items():
        fraction = abs(magnification(z_p, f_B, z_B)) * fourier_diameter / CHIP_SIZE
        ax.plot(z_p, fraction, color=color, ls=style, lw=2,
                label=f"$f_B$ = {f_B} mm, $z_B$ = {z_B} mm")
        print(f"f_B={f_B} z_B={z_B}: {fraction[0]:.2f} to {fraction[-1]:.2f}")
ax.axhline(1, color="0.35", ls="--", lw=1.5,
           label=f"Chip short side ({CHIP_SIZE:.2f} mm)")

ax.set(xlabel="Intermediate Fourier plane location $z_p$, mm",
       ylabel="Image diameter / chip short side",
       title=f"Fourier plane image size, {OBJ_MAG}x/{OBJ_NA} objective",
       xlim=(z_p[0], z_p[-1]), ylim=(0, 1.6))
ax.grid(color="0.92")
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left", ncols=2)

fig.savefig(OUTPUT, dpi=150)
