# /// script
# dependencies = ["matplotlib", "numpy"]
# ///
"""Plot Bertrand lens assembly length vs. z_p. Run with: uv run <this file>

Length is measured from the intermediate sample image plane to the sensor:

    L = z_B + 2 f_B + z_p',   z_p' = f_B^2 / (z_B - z_p)

Distances are in mm; z_p and z_B are negative to the left of the image plane.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

FOCAL_LENGTHS = {50: "#257de0", 75: "#f47230"}  # f_B: line color
Z_B = 0  # image plane to front focal plane of the Bertrand lens
MAX_LENGTH = 150  # available space
OUTPUT = Path(__file__).resolve().parents[2] / "images/bertrand-lens-system-length.png"

z_p = np.linspace(-2000, -165, 1000)  # virtual intermediate Fourier plane


def system_length(z_p, f_B, z_B=Z_B):
    return z_B + 2 * f_B + f_B**2 / (z_B - z_p)


fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
for f_B, color in FOCAL_LENGTHS.items():
    ax.plot(z_p, system_length(z_p, f_B), color=color, lw=2,
            label=f"$f_B$ = {f_B} mm")
ax.axhline(MAX_LENGTH, color="0.35", ls="--", lw=1.5,
           label=f"Available space ({MAX_LENGTH} mm)")

ax.set(xlabel="Intermediate Fourier plane location $z_p$, mm",
       ylabel="Image plane to sensor distance, mm",
       title=f"Bertrand lens system length ($z_B$ = {Z_B} mm)",
       xlim=(z_p[0], z_p[-1]), ylim=(80, 200))
ax.grid(color="0.92")
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left")

fig.savefig(OUTPUT, dpi=150)
