# Generates docker-sandboxes-schema.png for blog/docker-sandboxes-ai-agents.qmd.
# Run: uv run --with matplotlib python blog/img/_docker_sandboxes_schema.py
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"]})

CLOSED = "#009E73"   # door shut
NARROW = "#E69F00"   # door open, but narrowed
HOST = "#E8EEF5"
SBX = "#F3F3F3"
WALL = "#4A4A4A"
TXT = "#222222"
GREY = "#777777"

# (host resource, state, what the agent gets in my setup, sbx default)
ROWS = [
    ("Project folder", "narrow", "only the project, secrets :ro", "default: current dir, rw"),
    ("LLM API key",    "narrow", "placeholder sbx-cs-…, swapped by proxy", "default: secrets global"),
    ("GitHub token",   "closed", "removed, I push from the host", "default: injected into HTTPS"),
    ("SSH agent",      "closed", "forwarding off in sbx, ssh, VS Code", "default: forwarded"),
    ("Host browser",   "closed", "browser.enabled = false", "default: xdg-open on desktop"),
    ("VS Code window", "narrow", "IPC socket, disconnect when unattended", "default: agent fwd + prompts"),
    ("Network / LAN",  "narrow", "deny-all + one LLM host", "default: kit allow-lists"),
]

fig = plt.figure(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("white")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis("off")

top, bottom = 7.75, 0.95
wall_x0, wall_x1 = 6.55, 7.35

# regions
ax.add_patch(FancyBboxPatch((0.35, bottom), 5.9, top - bottom, boxstyle="round,pad=0,rounding_size=0.25",
                            fc=HOST, ec="none", zorder=0))
ax.add_patch(FancyBboxPatch((7.65, bottom), 8.0, top - bottom, boxstyle="round,pad=0,rounding_size=0.25",
                            fc=SBX, ec="none", zorder=0))
ax.text(0.6, top + 0.3, "Host: your machine", fontsize=22, color=TXT, va="bottom", weight="bold")
ax.text(7.9, top + 0.3, "Sandbox: microVM with the agent", fontsize=22, color=TXT, va="bottom", weight="bold")

# wall
ax.add_patch(Rectangle((wall_x0, bottom - 0.15), wall_x1 - wall_x0, top - bottom + 0.3, fc=WALL, ec="none",
                       hatch="//", zorder=2))
ax.text((wall_x0 + wall_x1) / 2, bottom - 0.45, "the wall", fontsize=15, color=WALL, ha="center", va="top",
        style="italic")

n = len(ROWS)
step = (top - bottom - 1.0) / (n - 1)
for i, (res, state, mine, default) in enumerate(ROWS):
    y = top - 0.5 - i * step
    col = CLOSED if state == "closed" else NARROW

    # host resource box
    ax.add_patch(FancyBboxPatch((0.7, y - 0.3), 2.75, 0.6, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="white", ec="#9AAABB", lw=1.2, zorder=3))
    ax.text(0.85, y, res, fontsize=16, color=TXT, va="center", zorder=4)
    ax.text(3.65, y, default, fontsize=11.5, color=GREY, va="center", style="italic", zorder=4)

    # door: a gap in the wall
    gap = 0.34
    ax.add_patch(Rectangle((wall_x0 - 0.01, y - gap / 2), wall_x1 - wall_x0 + 0.02, gap, fc="white",
                           ec="none", zorder=3))
    if state == "closed":
        ax.add_patch(Rectangle((wall_x0 + 0.08, y - gap / 2), wall_x1 - wall_x0 - 0.16, gap, fc=col,
                               ec="none", zorder=4))
        ax.add_patch(FancyArrowPatch((6.15, y), (wall_x0 + 0.02, y), arrowstyle="-|>", mutation_scale=16,
                                     lw=2, color=GREY, zorder=4))
    else:
        ax.add_patch(Rectangle((wall_x0 + 0.08, y - gap / 2), wall_x1 - wall_x0 - 0.16, 0.09, fc=col,
                               ec="none", zorder=4))
        ax.add_patch(Rectangle((wall_x0 + 0.08, y + gap / 2 - 0.09), wall_x1 - wall_x0 - 0.16, 0.09, fc=col,
                               ec="none", zorder=4))
        ax.add_patch(FancyArrowPatch((6.15, y), (8.0, y), arrowstyle="-|>", mutation_scale=16,
                                     lw=1.6, color=col, zorder=5))

    # what the agent gets
    ax.text(8.15, y, mine, fontsize=15, color=TXT if state == "narrow" else CLOSED, va="center", zorder=4)

# legend
ly = 0.35
ax.add_patch(Rectangle((0.7, ly - 0.14), 0.45, 0.28, fc=CLOSED, ec="none"))
ax.text(1.3, ly, "door closed", fontsize=14, color=TXT, va="center")
ax.add_patch(Rectangle((3.2, ly - 0.14), 0.45, 0.08, fc=NARROW, ec="none"))
ax.add_patch(Rectangle((3.2, ly + 0.06), 0.45, 0.08, fc=NARROW, ec="none"))
ax.text(3.8, ly, "door open, but narrowed", fontsize=14, color=TXT, va="center")
ax.text(7.9, ly, "grey italic: what sbx does by default", fontsize=14, color=GREY, va="center", style="italic")
ax.text(15.6, ly, "Figure: Julius Aka", fontsize=12, color=GREY, va="center", ha="right")

fig.savefig(Path(__file__).with_name("docker-sandboxes-schema.png"), dpi=100, facecolor="white")
