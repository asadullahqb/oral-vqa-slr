"""
Graphical Abstract for CMPB Submission
1200 × 628 px @ 100 DPI  →  12 × 6.28 inches
4-panel layout: PRISMA funnel | QUADAS-2 | Arch-Deploy Paradox | Research Agenda
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np

# ── Colour palette ──────────────────────────────────────────────────────────
C_HEADER   = "#1A3A5C"   # deep navy
C_BLUE     = "#2E86C1"   # primary blue
C_TEAL     = "#148F77"   # teal accent
C_AMBER    = "#E67E22"   # amber/orange
C_RED      = "#C0392B"   # red for high risk
C_GREEN    = "#27AE60"   # green for low risk
C_GREY     = "#95A5A6"   # grey for unclear
C_LTBLUE   = "#AED6F1"   # light blue fill
C_LTGREY   = "#F2F3F4"   # panel background
C_TEXT     = "#1C2833"   # dark text
C_WHITE    = "#FFFFFF"

FIG_W, FIG_H = 12.0, 6.28
DPI = 100

fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=C_WHITE)

# ── Top header bar ───────────────────────────────────────────────────────────
header_ax = fig.add_axes([0.0, 0.88, 1.0, 0.12])
header_ax.set_xlim(0, 1); header_ax.set_ylim(0, 1)
header_ax.axis("off")
header_ax.add_patch(mpatches.FancyBboxPatch(
    (0, 0), 1, 1, boxstyle="square,pad=0",
    facecolor=C_HEADER, edgecolor="none", transform=header_ax.transAxes, clip_on=False
))
header_ax.text(0.5, 0.6,
    "Visual Language Models for Oral Lesion Diagnosis: A Systematic Review",
    ha="center", va="center", fontsize=11, fontweight="bold",
    color=C_WHITE, transform=header_ax.transAxes)
header_ax.text(0.5, 0.18,
    "Computer Methods and Programs in Biomedicine  |  30 studies (2021–2026)  |  451 → 30 included",
    ha="center", va="center", fontsize=7.5, color="#AED6F1",
    transform=header_ax.transAxes)

# Panel positions: [left, bottom, width, height]  (in figure fraction)
PANEL_BOTTOM = 0.04
PANEL_H      = 0.78
GAP          = 0.012
PW           = (1.0 - 5 * GAP) / 4   # width of each panel

lefts = [GAP + i * (PW + GAP) for i in range(4)]

# ── Helper: panel background ─────────────────────────────────────────────────
def make_panel(left, title, title_color=C_HEADER):
    ax = fig.add_axes([left, PANEL_BOTTOM, PW, PANEL_H])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis("off")
    ax.add_patch(mpatches.FancyBboxPatch(
        (0, 0), 1, 1, boxstyle="round,pad=0.02",
        facecolor=C_LTGREY, edgecolor=C_HEADER, linewidth=0.8,
        transform=ax.transAxes, clip_on=False
    ))
    ax.text(0.5, 0.97, title, ha="center", va="top", fontsize=7.5,
            fontweight="bold", color=title_color)
    return ax


# ═══════════════════════════════════════════════════════════════════════════
# PANEL 1 – PRISMA Funnel
# ═══════════════════════════════════════════════════════════════════════════
ax1 = make_panel(lefts[0], "PRISMA Flow")

funnel_data = [
    (451, "Records identified"),
    (353, "After deduplication"),
    (66,  "Full-text assessed"),
    (30,  "Studies included"),
]
colours = [C_BLUE, C_BLUE, C_TEAL, C_GREEN]

# Draw trapezoid funnel steps
y_starts = [0.84, 0.65, 0.46, 0.27]
widths   = [0.82, 0.68, 0.54, 0.40]
heights  = [0.14] * 4

for i, ((n, label), ystart, wid, col) in enumerate(
        zip(funnel_data, y_starts, widths, colours)):
    x0 = 0.5 - wid / 2
    ax1.add_patch(FancyBboxPatch(
        (x0, ystart), wid, heights[i],
        boxstyle="round,pad=0.01",
        facecolor=col, edgecolor=C_WHITE, linewidth=0.8, alpha=0.9
    ))
    ax1.text(0.5, ystart + heights[i] / 2 + 0.02, str(n),
             ha="center", va="center", fontsize=10, fontweight="bold", color=C_WHITE)
    ax1.text(0.5, ystart + heights[i] / 2 - 0.03, label,
             ha="center", va="center", fontsize=6.0, color=C_WHITE)
    # Arrow between steps
    if i < 3:
        ax1.annotate("", xy=(0.5, y_starts[i + 1] + heights[i + 1]),
                     xytext=(0.5, ystart),
                     arrowprops=dict(arrowstyle="-|>", color=C_HEADER,
                                     lw=1.2, mutation_scale=10))

ax1.text(0.5, 0.07,
         "6 databases + Google Scholar\nJan 2021 – May 2026",
         ha="center", va="center", fontsize=6.2, color=C_TEXT,
         style="italic")


# ═══════════════════════════════════════════════════════════════════════════
# PANEL 2 – QUADAS-2 Stacked Bar Chart
# ═══════════════════════════════════════════════════════════════════════════
ax2 = make_panel(lefts[1], "Risk of Bias (QUADAS-2)")

domains  = ["Patient\nSelection", "Index\nTest", "Reference\nStandard", "Flow &\nTiming"]
low_pct  = [40, 55, 35, 45]
unc_pct  = [38, 30, 42, 35]
high_pct = [22, 15, 23, 20]

bar_w = 0.14
y_positions = [0.75, 0.57, 0.39, 0.21]

for i, (dom, lp, up, hp, yp) in enumerate(
        zip(domains, low_pct, unc_pct, high_pct, y_positions)):
    # Domain label
    ax2.text(0.12, yp + bar_w / 2, dom,
             ha="right", va="center", fontsize=5.8, color=C_TEXT)
    # Stacked bars
    x0 = 0.15
    scale = 0.80   # bar spans 80% of axis width
    ax2.add_patch(mpatches.Rectangle(
        (x0, yp), lp / 100 * scale, bar_w,
        facecolor=C_GREEN, edgecolor=C_WHITE, linewidth=0.5))
    ax2.add_patch(mpatches.Rectangle(
        (x0 + lp / 100 * scale, yp), up / 100 * scale, bar_w,
        facecolor=C_GREY, edgecolor=C_WHITE, linewidth=0.5))
    ax2.add_patch(mpatches.Rectangle(
        (x0 + (lp + up) / 100 * scale, yp), hp / 100 * scale, bar_w,
        facecolor=C_RED, edgecolor=C_WHITE, linewidth=0.5))
    # Percentage labels inside bars (only if wide enough)
    if lp >= 20:
        ax2.text(x0 + lp / 100 * scale / 2, yp + bar_w / 2,
                 f"{lp}%", ha="center", va="center", fontsize=5.5,
                 color=C_WHITE, fontweight="bold")
    if hp >= 15:
        ax2.text(x0 + (lp + up + hp / 2) / 100 * scale, yp + bar_w / 2,
                 f"{hp}%", ha="center", va="center", fontsize=5.5,
                 color=C_WHITE, fontweight="bold")

# Legend
leg_y = 0.08
for col, label in [(C_GREEN, "Low"), (C_GREY, "Unclear"), (C_RED, "High")]:
    ax2.add_patch(mpatches.Rectangle((leg_y, 0.03), 0.06, 0.06,
                                      facecolor=col, edgecolor=C_WHITE, linewidth=0.4))
    ax2.text(leg_y + 0.08, 0.06, label, fontsize=5.8, va="center", color=C_TEXT)
    leg_y += 0.28


# ═══════════════════════════════════════════════════════════════════════════
# PANEL 3 – Architecture-Deployment Paradox
# ═══════════════════════════════════════════════════════════════════════════
ax3 = make_panel(lefts[2], "Architecture–Deployment Paradox", title_color=C_AMBER)

categories = ["PEFT\nArchitectures", "Cloud\nOnly", "Partial\nEdge", "Full Edge\nValidated"]
values     = [73, 47, 26, 27]
bar_cols   = [C_BLUE, C_RED, C_AMBER, C_TEAL]

bar_h = 0.10
y_pos = [0.79, 0.60, 0.41, 0.22]
max_val = 80

for cat, val, yp, col in zip(categories, values, y_pos, bar_cols):
    bar_len = val / max_val * 0.72
    ax3.add_patch(FancyBboxPatch(
        (0.20, yp), bar_len, bar_h,
        boxstyle="round,pad=0.005",
        facecolor=col, edgecolor=C_WHITE, linewidth=0.6, alpha=0.92
    ))
    ax3.text(0.16, yp + bar_h / 2, cat,
             ha="right", va="center", fontsize=5.8, color=C_TEXT)
    ax3.text(0.20 + bar_len + 0.02, yp + bar_h / 2,
             f"{val}%", ha="left", va="center", fontsize=7.5,
             fontweight="bold", color=col)

# Annotation arrow: highlight paradox gap
ax3.annotate("", xy=(0.20 + 27 / max_val * 0.72, 0.27),
             xytext=(0.20 + 73 / max_val * 0.72, 0.84),
             arrowprops=dict(arrowstyle="<->", color=C_AMBER,
                             lw=1.5, mutation_scale=10))
ax3.text(0.78, 0.57, "Gap\n46 pp", ha="center", va="center",
         fontsize=6.0, color=C_AMBER, fontweight="bold",
         bbox=dict(boxstyle="round,pad=0.2", facecolor="#FEF9E7",
                   edgecolor=C_AMBER, linewidth=0.8))

ax3.text(0.5, 0.07,
         "73% use PEFT  ·  only 27% validate on real edge hardware",
         ha="center", va="center", fontsize=5.8, color=C_TEXT, style="italic")


# ═══════════════════════════════════════════════════════════════════════════
# PANEL 4 – Research Agenda
# ═══════════════════════════════════════════════════════════════════════════
ax4 = make_panel(lefts[3], "Research Priorities")

priorities = [
    ("1", C_TEAL,  "Edge Hardware\nValidation",
     "Benchmark on Jetson / Coral\nwith real-world latency targets", 0.82),
    ("2", C_BLUE,  "Explanation\nFaithfulness",
     "0% of studies evaluated\nXAI faithfulness/robustness", 0.55),
    ("3", C_AMBER, "Prospective\nClinical Trials",
     "No RCT evidence yet;\nstaged evaluation roadmap needed", 0.28),
]

box_h  = 0.22

for num, col, title, body, ytop in priorities:
    # Coloured left border strip
    ax4.add_patch(mpatches.Rectangle(
        (0.04, ytop - box_h + 0.02), 0.06, box_h - 0.02,
        facecolor=col, edgecolor="none", alpha=0.85
    ))
    # Number in strip
    ax4.text(0.07, ytop - box_h / 2 + 0.01, num,
             ha="center", va="center", fontsize=11,
             fontweight="bold", color=C_WHITE)
    # Title
    ax4.text(0.14, ytop - 0.02, title,
             ha="left", va="top", fontsize=6.8,
             fontweight="bold", color=col)
    # Body
    ax4.text(0.14, ytop - 0.09, body,
             ha="left", va="top", fontsize=5.8, color=C_TEXT,
             linespacing=1.3)

ax4.text(0.5, 0.05,
         "Immediate · 12-month · 36-month horizons",
         ha="center", va="center", fontsize=5.8,
         color=C_TEXT, style="italic")


# ── Save ─────────────────────────────────────────────────────────────────────
out_path = "/home/sandbox/graphical_abstract.png"
fig.savefig(out_path, dpi=DPI,
            facecolor=C_WHITE, pil_kwargs={"optimize": True})
plt.close(fig)

# Verify
from PIL import Image
import os
img = Image.open(out_path)
size_kb = os.path.getsize(out_path) / 1024
print(f"Saved: {out_path}")
print(f"Dimensions: {img.size[0]} × {img.size[1]} px")
print(f"File size : {size_kb:.1f} KB")
assert img.size[0] >= 1100, "Width too small"
assert size_kb < 5120, "File too large (> 5 MB)"
print("✓ All checks passed")
