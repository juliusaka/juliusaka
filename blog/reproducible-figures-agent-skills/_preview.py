# Generates preview.png, the listing image of this post. Run: uv run python _preview.py
# The data is made up for illustration.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CB = ["#E69F00", "#56B4E9", "#009E73", "#0072B2", "#D55E00", "#CC79A7"]
labels = ["Air-source", "Ground-source", "Groundwater", "Ice storage", "PVT collector", "Waste heat"]
vals = np.array([3.12, 4.05, 4.48, 3.71, 3.94, 5.16])

fig = plt.figure(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("white")

# --- before: default look, overlapping labels
ax1 = fig.add_axes([0.06, 0.30, 0.40, 0.55])
x = np.arange(len(vals))
ax1.bar(x, vals, width=0.95)
ax1.set_xticks(x, [l + " heat pump" for l in labels], rotation=33, fontsize=17)
for xi, v in zip(x, vals):
    ax1.text(xi + 0.25, v - 0.12, f"{v:.4f}", fontsize=23, rotation=15, ha="center", va="bottom")
ax1.set_ylabel("seasonal performance factor SPF (-)", fontsize=14)
ax1.tick_params(axis="y", labelsize=14)
ax1.set_title("v1, before looking", fontsize=24, color="#888888", loc="left", pad=16)

# --- after: kit-like style
plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})
ax2 = fig.add_axes([0.585, 0.30, 0.385, 0.55])
order = np.argsort(vals)
ax2.bar(x, vals[order], width=0.62, color=[CB[i] for i in order], zorder=2)
ax2.set_xticks(x, [{"Air-source":"Air\nsource","Ground-source":"Ground\nsource","Groundwater":"Ground-\nwater","Ice storage":"Ice\nstorage","PVT collector":"PVT\ncollector","Waste heat":"Waste\nheat"}[labels[i]] for i in order],
               fontsize=14, family="serif")
for xi, v in zip(x, vals[order]):
    ax2.text(xi, v + 0.08, f"{v:.1f}", ha="center", va="bottom", fontsize=16, family="serif")
ax2.set_ylim(0, 6)
ax2.set_ylabel("seasonal performance factor (-)", fontsize=14, family="serif")
ax2.tick_params(axis="y", labelsize=13)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="y", alpha=0.3, linewidth=0.8, zorder=0)
ax2.set_title("v4, after looking", fontsize=24, color="#0072B2", loc="left", pad=16, family="serif")

# arrow between panels with an eye glyph
fig.text(0.51, 0.58, "→", fontsize=70, ha="center", va="center", color="#444444")
fig.text(0.51, 0.70, "render\nlook\nfix", fontsize=15, ha="center", va="center", color="#444444",
         family="serif", linespacing=1.3)

from pathlib import Path
fig.savefig(Path(__file__).with_name("preview.png"), dpi=100, facecolor="white")
