"""Draw a top view of the patch antenna from the dimensions in hfss/RX_FINAL_2.aedt.

Usage (from the repository root):  python scripts/plot_layout.py
Requires: matplotlib
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parents[1] / "docs" / "images" / "antenna_layout.png"
COPPER, FR4, SLOT = "#c98a2b", "#dfe9d0", "#dfe9d0"

fig, ax = plt.subplots(figsize=(6, 6.4), dpi=150)
ax.add_patch(Rectangle((-25, 0), 50, 50, fc=FR4, ec="k", lw=1))               # substrate 50x50
ax.add_patch(Rectangle((-22, 10), 38, 27.5, fc=COPPER, ec="k", lw=0.8))       # patch 38x27.5
ax.add_patch(Rectangle((-1.5, 0), 3, 18, fc=COPPER, ec="k", lw=0.8))          # feed line 3x18
for x in (-2.5, 1.5):                                                         # inset gaps 1x8
    ax.add_patch(Rectangle((x, 10), 1, 8, fc=SLOT, ec="k", lw=0.6))
for x in (-16, 9):                                                            # slots 5x4
    ax.add_patch(Rectangle((x, 21.5), 5, 4, fc=SLOT, ec="k", lw=0.6))

ax.annotate("Patch 38 x 27.5 mm", (-3, 31), ha="center", fontsize=9)
ax.annotate("Feed 3 x 18 mm", (6, 3), fontsize=9)
ax.annotate("Inset gaps 1 x 8 mm", (4.5, 12), fontsize=8)
ax.annotate("Slots 5 x 4 mm", (-14, 27.5), fontsize=8)
ax.annotate("Lumped port", (-1.5, -2.5), ha="center", fontsize=9, color="crimson")
ax.set_xlim(-28, 28); ax.set_ylim(-5, 53); ax.set_aspect("equal")
ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
ax.set_title("Top view: 50 x 50 x 1.6 mm FR-4 (er = 4.4), ground plane on the bottom")
ax.title.set_fontsize(9)
fig.tight_layout()
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT)
print("Saved", OUT)
