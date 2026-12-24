"""
BarcaFutbol chart-lib for the 11 Dec 2026 scout report (family A of
skill/chart-styles.md), copied from the 9 Dec Fermín López profile chart-lib and
adapted; built on the house library's validator.

Credit and attribution follow Dev's rule of 5 Dec 2026:
  credit line  "Dev Das · BarcaFutbol · @HackrLife"
  attribution  "Data: Sofascore", small, dark grey, low contrast, bottom left.
The provider never appears in a title, subtitle or legend.

Every function takes prepared numbers (computed and traced by the build script),
renders, validates (house validator + an in-canvas check) and saves at 300 dpi
with a solid facecolor.
"""
from __future__ import annotations

import json
import math
import os
import sys
import textwrap
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Arc, Polygon

sys.path.insert(0, "/root/.claude/plugins/synced/5436a8ba-a233-438f-8284-5f7d16c671e8_908d7c90-2be7-42df-98ec-e11a57bc25c6/barcafutbol-match-review/skills/chart-system/references")
import barcafutbol_charts as bf  # noqa: E402  (house validator)

# ── tokens (chart-styles.md §1) ───────────────────────────────────────────────
BG_A = "#0d1117"
BG_B = "#0e0d12"
BARCA = "#a50044"
BARCA_TXT = "#e0457b"      # value text on dark where #a50044 is unreadable (lighter tint of BARCA)
OPP = "#4a7fb5"
GOLD = "#e8b000"
GOLD_B = "#e4b719"
TEXT = "#ffffff"
TEXT_B = "#f1f1f3"
DIM = "#8a97a6"
FAINT = "#5e6b7a"
CARD_BG = "#141b29"
CARD_ALT = "#1b2536"
BORDER = "#2a3546"
ASSIST = "#5aa0e0"
PITCH_LINE = "#2f3d52"
DATA_GREY = "#3a3a3a"
BARCA_FILL = "#220e1c"

def hu(fmt, v):
    """Format with ROUND_HALF_UP (Python's format rounds half-to-even on exact
    binary halves, e.g. 7.25 -> 7.2). fmt: '{:.Nf}', '{:+.Nf}' or '{:g}'."""
    from decimal import Decimal, ROUND_HALF_UP
    m = re.match(r"\{:(\+?)\.(\d)f\}", fmt)
    if m:
        q = Decimal(1).scaleb(-int(m.group(2)))
        d = Decimal(repr(float(v))).quantize(q, rounding=ROUND_HALF_UP)
        out = f"{d:.{int(m.group(2))}f}"
        if m.group(1) and d >= 0:
            out = "+" + out
        return out
    return fmt.format(v)


SUB = ""  # every chart passes its own scope line (league, season, sample)
CREDIT = "Dev Das · BarcaFutbol · @HackrLife"
ATTRIB = "Data: Sofascore"


def setup():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.sans-serif": ["DejaVu Sans"],
        "text.color": TEXT,
        "axes.labelcolor": DIM,
        "xtick.color": FAINT,
        "ytick.color": FAINT,
        "axes.edgecolor": BORDER,
        "axes.unicode_minus": False,
    })


def new_fig(w, h, bg=BG_A):
    setup()
    fig = plt.figure(figsize=(w, h))
    fig.patch.set_facecolor(bg)
    return fig


def header(fig, line1, line2, sub=None, top_in=0.28, s1=20, s2=13.5, s3=11.5,
           bg_b=False):
    """Two-line title plus the scope subtitle (league, season, sample), stacked
    by font height so they cannot overprint. Returns the figure-fraction y where
    the block ends. sub defaults to the module-level SUB set by the build."""
    sub = SUB if sub is None else sub
    H = fig.get_figheight()
    y = 1 - top_in / H
    fig.text(0.5, y, line1, ha="center", va="top", fontsize=s1, fontweight="bold",
             color=TEXT_B if bg_b else TEXT)
    y -= (s1 * 1.45 / 72) / H
    fig.text(0.5, y, line2, ha="center", va="top", fontsize=s2, fontweight="bold",
             color=TEXT_B if bg_b else TEXT)
    y -= (s2 * 1.5 / 72) / H
    fig.text(0.5, y, sub, ha="center", va="top", fontsize=s3, color=DIM)
    y -= (s3 * 1.5 / 72) / H
    return y


def footer(fig, size=8.5):
    fig.text(0.012, 0.012, ATTRIB, ha="left", va="bottom", fontsize=size - 1.5,
             color=DATA_GREY)
    fig.text(0.988, 0.012, CREDIT, ha="right", va="bottom", fontsize=size,
             color=FAINT)


def _inside(fig):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    W, Hh = fig.bbox.width, fig.bbox.height
    bad = []
    for t in fig.texts + [t for ax in fig.axes for t in ax.texts]:
        if not t.get_visible() or not t.get_text().strip():
            continue
        b = t.get_window_extent(r)
        if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > Hh + 1:
            bad.append(t.get_text()[:40])
    if bad:
        raise bf.ChartValidationError("text outside canvas: " + "; ".join(bad))


def save(fig, path, data=None, data_path=None):
    bf.validate(fig)
    _inside(fig)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=300, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close(fig)
    if data is not None and data_path:
        os.makedirs(os.path.dirname(data_path), exist_ok=True)
        with open(data_path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
    return path


def legend(ax, entries, loc="upper left", fontsize=9.5, marker=False, **kw):
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    hs = []
    for lbl, c in entries:
        if marker:
            hs.append(Line2D([0], [0], marker="o", ls="", markerfacecolor=c,
                             markeredgecolor="white", markersize=8, label=lbl))
        else:
            hs.append(Patch(facecolor=c, edgecolor="none", label=lbl))
    lg = ax.legend(handles=hs, loc=loc, fontsize=fontsize, facecolor=CARD_BG,
                   edgecolor=BORDER, labelcolor=TEXT, framealpha=0.95, **kw)
    return lg


# ── pitch geometry (metres, 105 x 68) ────────────────────────────────────────
L, W = 105.0, 68.0


def pitch_h(ax, lc=PITCH_LINE, lw=1.2):
    """Full pitch, horizontal, home team attacking right."""
    ax.add_patch(Rectangle((0, 0), L, W, fc="none", ec=lc, lw=lw))
    ax.plot([L / 2, L / 2], [0, W], color=lc, lw=lw)
    ax.add_patch(Circle((L / 2, W / 2), 9.15, fc="none", ec=lc, lw=lw))
    for x0, s in ((0, 1), (L, -1)):
        ax.add_patch(Rectangle((x0 if s == 1 else x0 - 16.5, W / 2 - 20.16), 16.5, 40.32, fc="none", ec=lc, lw=lw))
        ax.add_patch(Rectangle((x0 if s == 1 else x0 - 5.5, W / 2 - 9.16), 5.5, 18.32, fc="none", ec=lc, lw=lw))
        ax.plot([x0, x0], [W / 2 - 3.66, W / 2 + 3.66], color=TEXT, lw=2.4, alpha=.6)
    ax.set_xlim(-3, L + 3)
    ax.set_ylim(-3, W + 3)
    ax.set_aspect("equal")
    ax.axis("off")


def pitch_v(ax, half=False, lc=PITCH_LINE, lw=1.2, pad=2.5):
    """Vertical pitch, attacking up. x across 0..68, y along 0..105."""
    y0 = L / 2 if half else 0
    ax.add_patch(Rectangle((0, y0), W, L - y0, fc="none", ec=lc, lw=lw))
    if half:
        ax.add_patch(Arc((W / 2, L / 2), 18.3, 18.3, theta1=0, theta2=180, ec=lc, lw=lw))
    else:
        ax.plot([0, W], [L / 2, L / 2], color=lc, lw=lw)
        ax.add_patch(Circle((W / 2, L / 2), 9.15, fc="none", ec=lc, lw=lw))
    ends = [L] if half else [0, L]
    for e in ends:
        s = -1 if e == L else 1
        ax.add_patch(Rectangle((W / 2 - 20.16, e if s == 1 else e - 16.5), 40.32, 16.5, fc="none", ec=lc, lw=lw))
        ax.add_patch(Rectangle((W / 2 - 9.16, e if s == 1 else e - 5.5), 18.32, 5.5, fc="none", ec=lc, lw=lw))
        ax.plot([W / 2 - 3.66, W / 2 + 3.66], [e, e], color=TEXT, lw=2.4, alpha=.6)
        ax.plot([W / 2], [e + s * 11], marker="o", ms=2, color=lc)
    ax.set_xlim(-pad, W + pad)
    ax.set_ylim(y0 - pad, L + pad)
    ax.set_aspect("equal")
    ax.axis("off")


def place_labels(ax, items, fontsize=8.5, offsets=None, color=TEXT, weight="bold",
                 avoid=(), avoid_pts=(), r_px=None, bg=None):
    """items: [(x, y, text)] in data coords. Tries offsets until the label clears
    every label already placed (window-extent test)."""
    fig = ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    placed = [a.get_window_extent(r) for a in avoid]
    from matplotlib.transforms import Bbox
    rp = r_px if r_px is not None else fig.dpi * 0.12
    for (px, py) in avoid_pts:
        dx_, dy_ = ax.transData.transform((px, py))
        placed.append(Bbox([[dx_ - rp, dy_ - rp], [dx_ + rp, dy_ + rp]]))
    offsets = offsets or [(0, -3.6), (0, 3.2), (4.5, 0), (-4.5, 0), (0, -6.6), (0, 6.2),
                          (6.5, -3), (-6.5, -3), (6.5, 3), (-6.5, 3), (0, -9.5), (0, 9.2)]
    out = []
    for x, y, t, *c in items:
        col = c[0] if c else color
        best = None
        for dx, dy in offsets:
            ha = "center" if dx == 0 else ("left" if dx > 0 else "right")
            va = "top" if dy < 0 else ("bottom" if dy > 0 else "center")
            txt = ax.text(x + dx, y + dy, t, ha=ha, va=va, fontsize=fontsize,
                          fontweight=weight, color=col, zorder=12,
                          bbox=dict(boxstyle="round,pad=0.18", fc=bg, ec="none", alpha=0.9) if bg else None)
            b = txt.get_window_extent(r)
            if all(_ov(b, p) == 0 for p in placed):
                best = txt
                placed.append(b)
                break
            txt.remove()
        if best is None:  # last resort: keep first offset; validator will judge
            dx, dy = offsets[0]
            best = ax.text(x + dx, y + dy, t, ha="center", va="top", fontsize=fontsize,
                           fontweight=weight, color=col, zorder=12)
            placed.append(best.get_window_extent(r))
        out.append(best)
    return out


def _ov(a, b):
    dx = min(a.x1, b.x1) - max(a.x0, b.x0)
    dy = min(a.y1, b.y1) - max(a.y0, b.y0)
    return 0 if dx <= 0 or dy <= 0 else dx * dy


def style_ax(ax, grid_axis="x"):
    ax.set_facecolor(ax.figure.get_facecolor())
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(BORDER)
    ax.tick_params(colors=FAINT, labelsize=8.5)
    if grid_axis:
        ax.grid(axis=grid_axis, color="#ffffff", alpha=0.08)
        ax.set_axisbelow(True)


# ═════════════════════════════════════════════════════════════════════════════
# Charts
# ═════════════════════════════════════════════════════════════════════════════

def paired_bars(rows, path, line1, line2, labels=("Barcelona", "Celta Vigo"),
                colors=(BARCA, OPP), caption="Normalised to the higher value in each row",
                size=(11, 9.6), data=None, data_path=None, value_colors=None):
    """Spec 4.1 shape. rows: [(label, a, b, fmt)]"""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.22, 0.12, 0.70, top - 0.17])
    style_ax(ax, grid_axis=None)
    n = len(rows)
    vcols = value_colors or (BARCA_TXT if colors[0] == BARCA else colors[0], colors[1] if colors[1] != BARCA else BARCA_TXT)
    for i, (lbl, a, b, fmt) in enumerate(rows):
        y = n - i
        m = max(a, b) or 1
        ax.barh(y + .19, a / m * 100, height=.34, color=colors[0])
        ax.barh(y - .19, b / m * 100, height=.34, color=colors[1])
        ax.text(a / m * 100 + 1.5, y + .19, hu(fmt, a), va="center", fontsize=11, fontweight="bold", color=vcols[0])
        ax.text(b / m * 100 + 1.5, y - .19, hu(fmt, b), va="center", fontsize=11, fontweight="bold", color=vcols[1])
        ax.text(-2.5, y, lbl, ha="right", va="center", fontsize=11, color=DIM)
    ax.set_xlim(0, 118)
    ax.set_ylim(0.35, n + 1.15)
    ax.set_yticks([])
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel(caption, fontsize=9.5, color=DIM)
    legend(ax, list(zip(labels, colors)), loc="upper right")
    footer(fig)
    return save(fig, path, data, data_path)


def score_card(d, path, size=(13.33, 5.71), data=None, data_path=None):
    """Spec 4.2, family B."""
    w, h = size
    k = h / 5.71
    fig = new_fig(w, h, BG_B)
    H = h
    y = 1 - 0.25 / H
    fig.text(0.5, y, d["title"], ha="center", va="top", fontsize=24 * k, fontweight="bold", color=TEXT_B)
    y -= 24 * k * 1.45 / 72 / H
    fig.text(0.5, y, d["line2"], ha="center", va="top", fontsize=13 * k, fontweight="bold", color=TEXT_B)
    y -= 13 * k * 1.5 / 72 / H
    fig.text(0.5, y, SUB, ha="center", va="top", fontsize=11 * k, color=DIM)
    y -= 11 * k * 1.5 / 72 / H
    fig.text(0.5, y, d["venue_line"], ha="center", va="top", fontsize=10 * k, color=DIM)
    y -= 10 * k * 1.5 / 72 / H
    fig.text(0.5, y - 0.02, d["score"], ha="center", va="top", fontsize=78 * k, fontweight="bold", color=TEXT_B)
    xs = np.linspace(0.16, 0.84, 4)
    for x, (val, lbl) in zip(xs, d["stats"]):
        fig.text(x, 0.25, val, ha="center", va="bottom", fontsize=30 * k, fontweight="bold", color=GOLD_B)
        fig.text(x, 0.215, lbl, ha="center", va="top", fontsize=12 * k, color=DIM)
    fig.text(0.012, 0.015, ATTRIB, ha="left", va="bottom", fontsize=7.5, color=DATA_GREY)
    fig.text(0.988, 0.015, CREDIT, ha="right", va="bottom", fontsize=8.5, color=FAINT)
    return save(fig, path, data, data_path)


def avg_positions(home, away, path, line1, line2, data=None, data_path=None):
    """Two vertical pitches, each team attacking up. Points: dicts with
    name, x (0-100 along own attack), y (0-100, high = left), starter(bool), shirt."""
    fig = new_fig(12, 10.4)
    top = header(fig, line1, line2)
    axes = [fig.add_axes([0.03, 0.075, 0.46, top - 0.13]), fig.add_axes([0.51, 0.075, 0.46, top - 0.13])]
    for ax, pts, col, ttl in ((axes[0], home, BARCA, "Barcelona · 4-3-3 listed"), (axes[1], away, OPP, "Celta Vigo · 3-4-3 listed")):
        ax.set_facecolor(BG_A)
        pitch_v(ax, pad=4)
        items = []
        placed_xy = []
        for p in pts:
            X, Y = (100 - p["y"]) * W / 100, p["x"] * L / 100
            for (qx, qy) in placed_xy:
                if abs(X - qx) < 3.2 and abs(Y - qy) < 3.2:   # markers would overlap: nudge sideways
                    X = qx + (3.4 if X >= qx else -3.4)
            placed_xy.append((X, Y))
            if p["starter"]:
                ax.scatter([X], [Y], s=420, color=col, edgecolor="white", lw=1.3, zorder=8)
            else:
                ax.scatter([X], [Y], s=300, facecolor=BG_A, edgecolor=col, lw=2.0, zorder=7)
            ax.text(X, Y, str(p["shirt"]), ha="center", va="center", fontsize=8, fontweight="bold",
                    color=TEXT, zorder=9)
            items.append((X, Y, p["label"], TEXT if p["starter"] else DIM))
        place_labels(ax, items, fontsize=8.2, avoid_pts=[(i[0], i[1]) for i in items], r_px=fig.dpi * 0.13,
                     offsets=[(0, -3.4), (0, 3.4), (4.2, 0), (-4.2, 0), (0, -6.4), (0, 6.4),
                              (5, -3.5), (-5, -3.5), (5, 3.5), (-5, 3.5), (0, -8.5), (0, 8.5)])
        ax.text(W / 2, L + 5.2, ttl, ha="center", va="bottom", fontsize=11.5, fontweight="bold", color=col if col != BARCA else BARCA_TXT)
        ax.set_ylim(-4, L + 11)
    fig.text(0.5, 0.045, "Average positions from each player's touches · filled = starter, ring = substitute · overlapping markers nudged apart · both teams attack upward",
             ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def momentum(points, goals, path, line1, line2, data=None, data_path=None, subs=()):
    fig = new_fig(12, 6.2)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.07, 0.16, 0.90, top - 0.22])
    style_ax(ax, grid_axis="y")
    xs = [p["minute"] for p in points]
    vs = [p["value"] for p in points]
    ax.bar(xs, [max(v, 0) for v in vs], width=0.9, color=BARCA, zorder=3)
    ax.bar(xs, [min(v, 0) for v in vs], width=0.9, color=OPP, zorder=3)
    ax.axhline(0, color=BORDER, lw=1)
    ax.axvline(45.75, color=FAINT, ls="--", lw=1)
    ax.text(46.3, 92, "HT", fontsize=9, color=FAINT)
    for g in goals:
        yy = 104 if g["team"] == "home" else -104
        c = BARCA_TXT if g["team"] == "home" else OPP
        ax.scatter([g["minute"]], [yy * 0.86], marker="o", s=70, color=c, edgecolor="white", lw=.8, zorder=5)
        ax.text(g["minute"], yy * 0.86 + (9 if yy > 0 else -9), g["label"], ha="center",
                va="bottom" if yy > 0 else "top", fontsize=8.5, fontweight="bold", color=c)
    ax.set_xlim(0, 92)
    ax.set_ylim(-125, 125)
    ax.set_xticks(range(0, 91, 15))
    ax.set_yticks([-100, -50, 0, 50, 100])
    ax.set_yticklabels(["100", "50", "0", "50", "100"])
    ax.set_xlabel("Match minute", fontsize=10, color=DIM)
    ax.set_ylabel("Attacking pressure", fontsize=10, color=DIM)
    legend(ax, [("Barcelona pressure", BARCA), ("Celta Vigo pressure", OPP)], loc="lower left", fontsize=8.5)
    footer(fig)
    return save(fig, path, data, data_path)


def xg_race(home_shots, away_shots, path, line1, line2, size=(12, 6.4), data=None, data_path=None,
            annotate=(), end_labels=None, caption=None):
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.07, 0.17, 0.90, top - 0.23])
    style_ax(ax, grid_axis="y")
    for shots, col, fill, name in ((home_shots, BARCA, BARCA_FILL, "Barcelona"), (away_shots, OPP, "#16202e", "Celta Vigo")):
        t = [0] + [s["t"] for s in shots] + [95]
        cum = np.cumsum([0] + [s["xg"] for s in shots]).tolist()
        cum.append(cum[-1])
        ax.step(t, cum, where="post", color=col, lw=2.4, label=name, zorder=4)
        ax.fill_between(t, cum, step="post", color=col, alpha=0.12, zorder=2)
        c2 = np.cumsum([s["xg"] for s in shots])
        for s, cy in zip(shots, c2):
            if s["goal"]:
                ax.scatter([s["t"]], [cy], s=95, color=GOLD, edgecolor="white", lw=1, zorder=6)
        ev = end_labels[0 if col == BARCA else 1] if end_labels else cum[-1]
        ax.text(95.6, cum[-1], hu("{:.2f}", ev), va="center", fontsize=11, fontweight="bold",
                color=BARCA_TXT if col == BARCA else col)
    for txt, (x, y) in annotate:
        ax.text(x, y, txt, fontsize=8.6, color=DIM, ha="left", va="center")
    ax.axvline(45, color=FAINT, ls="--", lw=1)
    ax.text(45.5, ax.get_ylim()[1] if False else 3.55, "HT", fontsize=9, color=FAINT)
    ax.set_xlim(0, 101)
    ax.set_ylim(0, 3.75)
    ax.set_xticks(range(0, 91, 15))
    ax.set_xlabel("Match minute (stoppage time placed at its clock minute)", fontsize=10, color=DIM)
    ax.set_ylabel("Cumulative xG", fontsize=10, color=DIM)
    from matplotlib.lines import Line2D
    hs = [Line2D([0], [0], color=BARCA, lw=2.4, label="Barcelona"),
          Line2D([0], [0], color=OPP, lw=2.4, label="Celta Vigo"),
          Line2D([0], [0], marker="o", ls="", markerfacecolor=GOLD, markeredgecolor="white", markersize=8, label="Goal")]
    ax.legend(handles=hs, loc="upper left", fontsize=9, facecolor=CARD_BG, edgecolor=BORDER, labelcolor=TEXT)
    if caption:
        fig.text(0.5, 0.045, caption, ha="center", fontsize=8.6, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def goal_timeline(goals, subs, path, line1, line2, data=None, data_path=None):
    """Spec 4.3 plus a substitution rail under the axis."""
    fig = new_fig(13, 7.4)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.06, 0.30, 0.91, top - 0.35])
    style_ax(ax, grid_axis="y")
    for side, col, fill in (("home", BARCA, BARCA_FILL), ("away", OPP, "#16202e")):
        gs = [g for g in goals if g["team"] == side]
        xs, ys = [0], [0]
        for i, g in enumerate(gs):
            xs.append(g["minute"]); ys.append(i + 1)
        xs.append(93); ys.append(len(gs))
        ax.step(xs, ys, where="post", color=col, lw=2.2, zorder=4)
        ax.fill_between(xs, ys, step="post", color=col, alpha=.13, zorder=2)
        for i, g in enumerate(gs):
            ax.scatter([g["minute"]], [i + 1], s=70, color=col, edgecolor="white", lw=.8, zorder=6)
            lc = BARCA_TXT if side == "home" else OPP
            dy = 0.42 if side == "home" else 0.42
            ax.text(g["minute"], i + 1 + dy, f"{g['scorer']}\n{g['minute']}'", ha="center", va="bottom",
                    fontsize=9.5, fontweight="bold", color=lc, linespacing=1.1,
                    bbox=dict(boxstyle="round,pad=0.3", facecolor=BG_A, edgecolor=col, lw=1))
    ax.axvline(45, color=FAINT, ls="--", lw=1)
    ax.text(45.6, 5.55, "HT", fontsize=9, color=FAINT)
    ax.set_xlim(0, 93)
    ax.set_ylim(0, 6)
    ax.set_yticks(range(0, 6))
    ax.set_xticks(range(0, 91, 15))
    ax.set_xlabel("Match Minutes", fontsize=10, color=DIM)
    ax.set_ylabel("Goals", fontsize=10, color=DIM)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([0], [0], color=BARCA, lw=2.2, label="Barcelona"),
                       Line2D([0], [0], color=OPP, lw=2.2, label="Celta Vigo")],
              loc="upper left", fontsize=9.5, facecolor=CARD_BG, edgecolor=BORDER, labelcolor=TEXT)
    # substitution rail
    rail = fig.add_axes([0.06, 0.06, 0.91, 0.16])
    rail.set_facecolor(BG_A)
    rail.set_xlim(0, 93); rail.set_ylim(-0.1, 2.2); rail.axis("off")
    rail.text(0, 2.05, "SUBSTITUTIONS", fontsize=8.5, fontweight="bold", color=DIM, va="top")
    cnt = {"home": 0, "away": 0}
    for s in subs:
        k = cnt[s["team"]]; cnt[s["team"]] += 1
        row = (1.75 if k % 2 == 0 else 1.25) if s["team"] == "home" else (0.62 if k % 2 == 0 else 0.15)
        col = BARCA_TXT if s["team"] == "home" else OPP
        rail.scatter([s["minute"]], [row], marker="^", s=55, color=col, zorder=3)
        rail.text(s["minute"] + 0.9, row, s["label"], fontsize=7.6, color=col, va="center")
    rail.plot([0, 93], [0.95, 0.95], color=BORDER, lw=.8)
    footer(fig)
    return save(fig, path, data, data_path)


def shot_map(shots, path, line1, line2, size=(12, 8.6), data=None, data_path=None, label_goals=True):
    """Full pitch, Barcelona attack right, Celta attack left. Size by xG."""
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2)
    axh = top - 0.17
    ax = fig.add_axes([0.04, 0.12, 0.92, axh])
    ax.set_facecolor(BG_A)
    pitch_h(ax)
    items = []
    for s in shots:
        col = BARCA if s["team"] == "home" else OPP
        sz = 60 + s["xg"] * 1300
        if s["goal"]:
            ax.scatter([s["X"]], [s["Y"]], s=sz, color=col, edgecolor=GOLD, lw=2.2, zorder=6, alpha=.95)
            if label_goals and s.get("off"):
                dx, dy = s["off"]
                ax.annotate(s["label"], (s["X"], s["Y"]), xytext=(s["X"] + dx, s["Y"] + dy), ha="center",
                            va="bottom" if dy > 0 else "top", fontsize=8.4, fontweight="bold", color=GOLD, zorder=13,
                            bbox=dict(boxstyle="round,pad=0.22", fc=BG_A, ec=GOLD, lw=0.8),
                            arrowprops=dict(arrowstyle="-", color=GOLD, lw=0.9, shrinkA=0, shrinkB=4))
            elif label_goals:
                items.append((s["X"], s["Y"], s["label"], GOLD))
        else:
            ax.scatter([s["X"]], [s["Y"]], s=sz, facecolor="none", edgecolor=col, lw=1.6, zorder=5,
                       alpha=.95)
    place_labels(ax, items, fontsize=8.2, offsets=[(0, -3.2), (0, 3.2), (-3.5, 0), (3.5, 0), (0, -6), (0, 6),
                                                    (-4, -4), (-4, 4), (4, -4), (4, 4)])
    ax.text(L * 0.75, W + 2.0, "Barcelona attack  →", ha="center", va="bottom", fontsize=10, fontweight="bold", color=BARCA_TXT)
    ax.text(L * 0.25, W + 2.0, "←  Celta Vigo attack", ha="center", va="bottom", fontsize=10, fontweight="bold", color=OPP)
    ax.set_ylim(-3, W + 7)
    # size key
    fig.text(0.5, 0.075, "Circle area = xG of the shot · filled with gold ring = goal · open = no goal",
             ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def xg_card(d, path, line1, line2, data=None, data_path=None):
    """xG comparison card: butterfly bars per metric plus by-half xG and the
    goals-minus-xG line."""
    fig = new_fig(11, 9)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.06, 0.29, 0.88, top - 0.33])
    ax.set_facecolor(BG_A)
    ax.axis("off")
    rows = d["rows"]
    n = len(rows)
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-0.6, n + 0.2)
    ax.text(-0.62, n - 0.05, "BARCELONA", ha="center", fontsize=12, fontweight="bold", color=BARCA_TXT)
    ax.text(0.62, n - 0.05, "CELTA VIGO", ha="center", fontsize=12, fontweight="bold", color=OPP)
    for i, (lbl, a, b, fmt) in enumerate(rows):
        y = n - 1 - i
        m = max(a, b) or 1
        ax.barh(y, -a / m * 0.9, left=-0.21, height=0.5, color=BARCA)
        ax.barh(y, b / m * 0.9, left=0.21, height=0.5, color=OPP)
        ax.text(0, y, lbl, ha="center", va="center", fontsize=9, color=DIM)
        ax.text(-0.21 - a / m * 0.9 - 0.03, y, hu(fmt, a), ha="right", va="center", fontsize=11.5, fontweight="bold", color=BARCA_TXT)
        ax.text(0.21 + b / m * 0.9 + 0.03, y, hu(fmt, b), ha="left", va="center", fontsize=11.5, fontweight="bold", color=OPP)
    # by-half panel
    bx = fig.add_axes([0.08, 0.075, 0.84, 0.17])
    bx.set_facecolor(BG_A)
    bx.axis("off")
    bx.set_xlim(0, 1); bx.set_ylim(0, 1)
    bx.add_patch(FancyBboxPatch((0.0, 0.05), 1.0, 0.9, boxstyle="round,pad=0.01,rounding_size=0.03",
                                fc=CARD_BG, ec=BORDER, lw=1))
    cols = d["halves"]
    xs = [0.17, 0.5, 0.83]
    for x, (ttl, a, b) in zip(xs, cols):
        bx.text(x, 0.78, ttl, ha="center", fontsize=9.5, color=DIM)
        bx.text(x - 0.07, 0.36, a, ha="center", fontsize=17, fontweight="bold", color=BARCA_TXT)
        bx.text(x, 0.36, "v", ha="center", fontsize=11, color=FAINT)
        bx.text(x + 0.07, 0.36, b, ha="center", fontsize=17, fontweight="bold", color=OPP)
    footer(fig)
    return save(fig, path, data, data_path)


def team_radar(axes_vals, path, line1, line2, data=None, data_path=None):
    """Spec 4.6. axes_vals: [(label, home, away)] raw; normalised to the higher."""
    fig = new_fig(10.5, 10.8)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.15, 0.135, 0.70, top - 0.235], polar=True)
    ax.set_facecolor(BG_A)
    n = len(axes_vals)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    ang += ang[:1]
    for side, col, a in (("home", BARCA, .30), ("away", OPP, .25)):
        vals = []
        for lbl, h, aw in axes_vals:
            m = max(h, aw) or 1
            vals.append((h if side == "home" else aw) / m * 100)
        vals += vals[:1]
        ax.plot(ang, vals, "o--", color=col, lw=2.5, markersize=6)
        ax.fill(ang, vals, color=col, alpha=a)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels([f"{l}\n{h:g} v {aw:g}" for l, h, aw in axes_vals], fontsize=10, fontweight="bold", color=TEXT)
    ax.set_ylim(0, 100)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=7.5, color=FAINT)
    ax.grid(color="#ffffff", alpha=.12, ls=(0, (2, 4)))
    ax.spines["polar"].set_color(BORDER)
    ax.tick_params(axis="x", pad=30)
    fig.text(0.03, top - 0.01, "", fontsize=1)
    lg_ax = fig.add_axes([0.02, top - 0.09, 0.2, 0.07]); lg_ax.axis("off")
    legend(lg_ax, [("Barcelona", BARCA), ("Celta Vigo", OPP)], loc="upper left")
    fig.text(0.5, 0.045, "Each axis normalised: the higher of the two teams = 100 · raw values under each label (Barcelona v Celta)",
             ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def goal_card(g, path, line1, line2, data=None, data_path=None, team_col=BARCA):
    """Spec 4.5 single card. g holds: minute, scorer, score, how, fact, edit,
    actions [(kind, x0,y0,x1,y1,name, is_assist)], shot (x,y), goal_h, goal_z,
    xg, xgot, carry_m, shot_m, gk (x,y) or None. Coordinates in attack frame
    (x 0-100 towards goal, y 0-100 high = left)."""
    fig = new_fig(8, 11)
    top = header(fig, line1, line2, s1=18, s2=12.5, s3=10.5)
    # card
    cy0, cy1 = 0.05, top - 0.01
    fig.patches.append(FancyBboxPatch((0.04, cy0), 0.92, cy1 - cy0, boxstyle="round,pad=0,rounding_size=0.015",
                                      transform=fig.transFigure, fc=CARD_BG, ec=BORDER, lw=1, zorder=-5))
    H = fig.get_figheight()
    y = cy1 - 0.025
    fig.text(0.08, y, f"{g['minute_label']}", ha="left", va="top", fontsize=20, fontweight="bold", color=GOLD)
    fig.text(0.08 + 0.022 * len(g['minute_label']) + 0.02, y, g["scorer"], ha="left", va="top", fontsize=18, fontweight="bold", color=TEXT)
    fig.text(0.92, y - 0.004, f" {g['score']} ", ha="right", va="top", fontsize=12, fontweight="bold", color=TEXT,
             bbox=dict(boxstyle="round,pad=0.35", fc=CARD_ALT, ec=BORDER))
    y -= 0.045
    fig.text(0.08, y, g["how"], ha="left", va="top", fontsize=10.5, color=DIM)
    y -= 0.03
    fact = textwrap.fill(g["fact"], 78)
    fig.text(0.08, y, fact, ha="left", va="top", fontsize=9.6, color="#c9d1da", linespacing=1.35)
    y -= 0.0185 * (fact.count("\n") + 1) + 0.01
    ed = textwrap.fill(g["edit"], 82)
    fig.text(0.08, y, ed, ha="left", va="top", fontsize=9.2, style="italic", color=FAINT, linespacing=1.35)
    y -= 0.0175 * (ed.count("\n") + 1) + 0.012
    # goal mouth
    gm = fig.add_axes([0.25, y - 0.095, 0.5, 0.09])
    gm.set_facecolor(CARD_BG)
    gm.set_xlim(-1.2, 8.52); gm.set_ylim(-0.25, 3.0); gm.axis("off")
    for xx in np.arange(0, 7.33, 0.6):
        gm.plot([xx, xx], [0, 2.44], color="#22304a", lw=.6)
    for yy in np.arange(0, 2.45, 0.4):
        gm.plot([0, 7.32], [yy, yy], color="#22304a", lw=.6)
    gm.plot([0, 0, 7.32, 7.32], [0, 2.44, 2.44, 0], color=TEXT, lw=2.4)
    gm.plot([-1.2, 8.52], [0, 0], color=PITCH_LINE, lw=1)
    gx, gz = g["goal_mouth"]
    gm.scatter([gx], [gz], s=120, color=GOLD, edgecolor="white", lw=1.2, zorder=5)
    gm.text(-0.2, 1.2, "LEFT", ha="right", va="center", fontsize=7, color=FAINT)
    gm.text(7.52, 1.2, "RIGHT", ha="left", va="center", fontsize=7, color=FAINT)
    y -= 0.105
    # pitch (attacking half, goal at top)
    ph = y - 0.135
    pax = fig.add_axes([0.08, 0.135, 0.84, ph])
    pax.set_facecolor(CARD_ALT)
    along = [a[1] for a in g["actions"]] + [a[3] for a in g["actions"] if a[3] is not None] + [g["shot"][0]]
    ymin = min(along) * L / 100
    full = ymin < L / 2 + 2
    pitch_v(pax, half=not full, lc=PITCH_LINE, pad=1.5)
    pax.patch.set_visible(True)
    y0 = max(0, min(L / 2, ymin - 5)) if full else L / 2
    pax.set_ylim(y0 - 1.5, L + 2)

    def P(x, yy):
        return (100 - yy) * W / 100, x * L / 100
    labels = []
    for kind, x0, y0_, x1, y1, name, is_ast in g["actions"]:
        a0 = P(x0, y0_)
        if kind == "pass" and x1 is not None:
            a1 = P(x1, y1)
            col = ASSIST if is_ast else "#7d8a9a"
            pax.annotate("", xy=a1, xytext=a0, arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8 if is_ast else 1.2,
                         ls=(0, (1, 1.6)) if is_ast else "-", shrinkA=0, shrinkB=0), zorder=6)
            pax.scatter([a0[0]], [a0[1]], s=40, color=col, zorder=7)
            labels.append((a0[0], a0[1], name, ASSIST if is_ast else DIM))
        elif kind == "carry":
            a1 = P(x1, y1)
            pax.plot([a0[0], a1[0]], [a0[1], a1[1]], color="#9aa7b6", lw=1.5, ls=(0, (4, 3)), zorder=6)
            mx, my = (a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2
            labels.append((mx, my, "carried " + hu("{:.0f}", is_ast if not isinstance(is_ast, bool) else g['carry_m']) + " m", "#9aa7b6"))
        elif kind == "save":
            pax.scatter([a0[0]], [a0[1]], s=60, marker="X", color=DIM, zorder=7)
            labels.append((a0[0], a0[1], f"{name} shot saved", DIM))
    sx, sy = P(*g["shot"])
    gx_p = W / 2 + (gx - 3.66)
    pax.plot([sx, gx_p], [sy, L], color=GOLD, lw=2.2, zorder=8)
    pax.scatter([sx], [sy], s=150, color=GOLD, edgecolor="white", lw=1.4, zorder=9)
    labels.append((sx, sy, g["scorer"], GOLD))
    if g.get("gk"):
        kx, ky = P(*g["gk"])
        pax.scatter([kx], [ky], s=70, marker="s", color="#cfd6de", edgecolor=CARD_ALT, zorder=8)
        labels.append((kx, ky, g["gk_label"], "#cfd6de"))
    sft = pax.text(W - 0.8, y0 - 0.6, "shot from " + hu("{:.0f}", g['shot_m']) + " m", ha="right", va="bottom", fontsize=8, color=FAINT, zorder=10)
    place_labels(pax, labels, fontsize=7.8, avoid=(sft,), avoid_pts=[(l[0], l[1]) for l in labels if not str(l[2]).startswith("carried")], r_px=fig.dpi * 0.07, bg=CARD_ALT,
                 offsets=[(0, -2.0), (0, 2.0), (2.5, 0), (-2.5, 0), (0, -4.2), (0, 4.2), (3, -2.5), (-3, -2.5), (3, 2.5), (-3, 2.5)])
    # rail
    rail = fig.add_axes([0.10, 0.065, 0.80, 0.05])
    rail.set_facecolor(CARD_BG); rail.axis("off")
    rail.set_xlim(0, 1.18); rail.set_ylim(-1, 1)
    xg, xgot = g["xg"], g["xgot"]
    rail.plot([0, 1], [0, 0], color=BORDER, lw=3)
    rail.plot([xg, xgot], [0, 0], color=GOLD, lw=5)
    rail.scatter([xg], [0], s=70, color="#9aa7b6", zorder=4)
    rail.scatter([xgot], [0], s=90, color=GOLD, zorder=5)
    left, right = (xg, xgot) if xg <= xgot else (xgot, xg)
    rail.text(xg, -0.45, "xG " + hu("{:.2f}", xg), ha="center", va="top", fontsize=8.5, color=DIM)
    rail.text(xgot, 0.42, "xGOT " + hu("{:.2f}", xgot), ha="center", va="bottom", fontsize=9, fontweight="bold", color=GOLD)
    dlt = xgot - xg
    rail.text(1.17, 0, hu("{:+.3f}", dlt) if abs(dlt) < 0.005 else hu("{:+.2f}", dlt), ha="right", va="center", fontsize=10, fontweight="bold", color=GOLD,
              bbox=dict(boxstyle="round,pad=0.3", fc="#3a2e08", ec=GOLD, lw=.8))
    footer(fig)
    return save(fig, path, data, data_path)


def hbar_groups(groups, path, line1, line2, size=(12, 8), data=None, data_path=None, note=None, row_colors=None):
    """Side-by-side horizontal bar panels sharing one player axis.
    groups: [(panel_title, {player: value}, fmt)] ; order from first panel."""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    order = list(groups[0][1].keys())
    k = len(groups)
    left0, gap = 0.17, 0.035
    wpan = (0.97 - left0 - gap * (k - 1)) / k
    for gi, (ttl, vals, fmt) in enumerate(groups):
        ax = fig.add_axes([left0 + gi * (wpan + gap), 0.12, wpan, top - 0.20])
        style_ax(ax, grid_axis="x")
        ys = np.arange(len(order))[::-1]
        v = [vals.get(p, 0) for p in order]
        m = max(v) or 1
        if row_colors:
            cols_ = [row_colors.get(p, "#55606e") for p in order]
            ax.barh(ys, v, color=cols_, height=0.62)
            for yy, x, c in zip(ys, v, cols_):
                ax.text(x + m * 0.03, yy, hu(fmt, x) if "f}" in fmt else fmt.format(x), va="center", fontsize=9.5,
                        fontweight="bold", color=BARCA_TXT if c == BARCA else (c if c != "#55606e" else DIM))
        else:
            ax.barh(ys, v, color=[BARCA if x == m else "#6d2343" for x in v], height=0.62)
            for yy, x in zip(ys, v):
                ax.text(x + m * 0.03, yy, hu(fmt, x), va="center", fontsize=9.5, fontweight="bold",
                        color=BARCA_TXT if x == m else DIM)
        ax.set_xlim(0, m * 1.35)
        ax.set_ylim(-0.6, len(order) - 0.4)
        ax.set_yticks(ys if gi == 0 else [])
        if gi == 0:
            ax.set_yticklabels(order, fontsize=10, color=TEXT)
        ax.tick_params(axis="y", length=0)
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
        ax.set_title(ttl, fontsize=11, fontweight="bold", color=TEXT, pad=8)
    if note:
        fig.text(0.5, 0.06, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def scatter_cf(players, path, line1, line2, data=None, data_path=None, label=()):
    fig = new_fig(11.5, 9.4)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.09, 0.11, 0.87, top - 0.17])
    style_ax(ax, grid_axis="both")
    ax.spines["left"].set_visible(True); ax.spines["left"].set_color(BORDER)
    items = []
    for p in players:
        col = BARCA if p["team"] == "home" else OPP
        on = p["name"] in label
        ax.scatter([p["xa"]], [p["xg"]], s=150 if on else 55, color=col, edgecolor="white" if on else "none",
                   lw=1.2, alpha=.95 if on else .6, zorder=5 if on else 3)
        if on:
            items.append((p["xa"], p["xg"], p["name"], TEXT))
    ax.set_xlim(-0.03, 0.62)
    ax.set_ylim(-0.08, 1.38)
    place_labels(ax, items, fontsize=9.5, avoid_pts=[(i[0], i[1]) for i in items], r_px=fig.dpi * 0.07,
                 offsets=[(0.012, 0), (-0.012, 0), (0.012, 0.045), (0.012, -0.045), (-0.012, 0.045), (-0.012, -0.045),
                          (0, 0.08), (0, -0.08), (0.03, 0.09), (0.03, -0.09)])
    for x, y, t, ha, va in ((0.01, 0.985, "Finisher", "left", "top"), (0.99, 0.985, "Creator and finisher", "right", "top"),
                            (0.99, 0.015, "Creator", "right", "bottom")):
        ax.text(x, y, t, transform=ax.transAxes, ha=ha, va=va, fontsize=9.5, style="italic", color=FAINT)
    ax.set_xlabel("Expected assists (xA)", fontsize=11, color=DIM)
    ax.set_ylabel("Expected goals (xG)", fontsize=11, color=DIM)
    legend(ax, [("Barcelona", BARCA), ("Celta Vigo", OPP)], loc="center right", marker=True)
    footer(fig)
    return save(fig, path, data, data_path)


def pizza(metrics, path, line1, line2, data=None, data_path=None, centre="", note=""):
    """metrics: [(label, display, pct)] percentile 0-100 within a stated set."""
    fig = new_fig(10.5, 11.2)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.16, 0.17, 0.68, top - 0.27], polar=True)
    ax.set_facecolor(BG_A)
    ax.set_theta_offset(np.pi / 2); ax.set_theta_direction(-1)
    n = len(metrics)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    width = 2 * np.pi / n * 0.9
    for a, (lbl, disp, pct) in zip(ang, metrics):
        ax.bar(a, 100, width=width, bottom=20, color="#1a2434", edgecolor=BG_A, lw=2)
        col = BARCA if pct >= 70 else ("#0057B8" if pct >= 50 else "#55606e")
        ax.bar(a, max(pct, 3), width=width, bottom=20, color=col, edgecolor=BG_A, lw=2)
        ax.text(a, 20 + max(pct / 2, 11), disp, ha="center", va="center", fontsize=11, fontweight="bold",
                color=TEXT, bbox=dict(boxstyle="round,pad=0.2", fc=BG_A, ec="none", alpha=.75))
    ax.set_ylim(0, 128)
    ax.set_xticks(ang)
    ax.set_xticklabels([m[0] for m in metrics], fontsize=10, fontweight="bold", color=TEXT)
    ax.tick_params(axis="x", pad=14)
    ax.set_yticks([]); ax.grid(False); ax.spines["polar"].set_visible(False)
    ax.text(0, 0, centre, ha="center", va="center", fontsize=12, fontweight="bold", color=GOLD)
    lg = fig.add_axes([0.02, 0.055, 0.96, 0.03]); lg.axis("off")
    tiers = [("70th percentile and above", BARCA, lambda p: p >= 70), ("50-69th percentile", "#0057B8", lambda p: 50 <= p < 70),
             ("Below 50th", "#55606e", lambda p: p < 50)]
    used = [(l, c) for l, c, f in tiers if any(f(m[2]) for m in metrics)]
    legend(lg, used, loc="center", ncol=len(used), fontsize=8.5)
    if note:
        fig.text(0.5, 0.095, note, ha="center", fontsize=8.6, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def versus_bars(rows, path, line1, line2, subject, data=None, data_path=None, size=(12, 8.4), note=None):
    """rows: [(metric, subject_val, best_other_val, best_other_name, fmt)]"""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.25, 0.12, 0.70, top - 0.18])
    style_ax(ax, grid_axis=None)
    n = len(rows)
    for i, (lbl, a, b, bn, fmt) in enumerate(rows):
        y = n - i
        m = max(a, b) or 1
        ax.barh(y + .18, a / m * 100, height=.32, color=BARCA)
        ax.barh(y - .18, b / m * 100, height=.32, color="#55606e")
        ax.text(a / m * 100 + 1.2, y + .18, hu(fmt, a), va="center", fontsize=10.5, fontweight="bold", color=BARCA_TXT)
        ax.text(b / m * 100 + 1.2, y - .18, f"{hu(fmt, b)}  {bn}", va="center", fontsize=9.5, color=DIM)
        ax.text(-2, y, lbl, ha="right", va="center", fontsize=10.5, color=TEXT)
    ax.set_xlim(0, 135); ax.set_ylim(0.35, n + 1.7)
    ax.set_yticks([]); ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    legend(ax, [(subject, BARCA), ("Next best Barcelona player", "#55606e")], loc="upper right", fontsize=9)
    if note:
        fig.text(0.5, 0.06, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def matrix(rows, cols, vals, disp, path, line1, line2, data=None, data_path=None, note=None):
    """Per-90 table: rows labels, cols labels, vals[i][j] numbers used for
    shading (normalised per column), disp[i][j] strings printed."""
    fig = new_fig(13, 6.8)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.20, 0.13, 0.78, top - 0.25])
    ax.set_facecolor(BG_A)
    nr, nc = len(rows), len(cols)
    V = np.array([[np.nan if v is None else v for v in row] for row in vals], dtype=float)
    for j in range(nc):
        col = V[:, j]
        allnan = bool(np.all(np.isnan(col)))
        lo, hi = (0, 0) if allnan else (np.nanmin(col), np.nanmax(col))
        for i in range(nr):
            if np.isnan(col[i]):
                fc = CARD_BG   # descriptive column (not shaded)
            else:
                t = 0.5 if hi == lo else (col[i] - lo) / (hi - lo)
                fc = matplotlib.colors.to_hex(np.array(matplotlib.colors.to_rgb(CARD_BG)) * (1 - t) + np.array(matplotlib.colors.to_rgb(BARCA)) * t)
            ax.add_patch(Rectangle((j, nr - 1 - i), 0.96, 0.92, fc=fc, ec="none"))
            ax.text(j + 0.48, nr - 1 - i + 0.46, disp[i][j], ha="center", va="center", fontsize=10.5,
                    fontweight="bold", color=TEXT)
    for j, c in enumerate(cols):
        ax.text(j + 0.48, nr + 0.12, c, ha="center", va="bottom", fontsize=9, color=DIM, linespacing=1.1)
    for i, r in enumerate(rows):
        ax.text(-0.1, nr - 1 - i + 0.46, r, ha="right", va="center", fontsize=10.5, color=TEXT, fontweight="bold", linespacing=1.25)
    ax.set_xlim(0, nc); ax.set_ylim(0, nr + 0.85)
    ax.axis("off")
    if note:
        fig.text(0.5, 0.06, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def bench_impact(pairs, path, line1, line2, size=(12, 7.6), data=None, data_path=None, note=None):
    """pairs: [(starter_label, starter_val, sub_label, sub_val)] values = xG + xA
    (raw), labels include minutes."""
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.30, 0.15, 0.62, top - 0.21])
    style_ax(ax, grid_axis="x")
    n = len(pairs)
    m = max(max(p[1], p[3]) for p in pairs)
    for i, (sl, sv, bl, bv) in enumerate(pairs):
        y = (n - i) * 1.25
        ax.barh(y + .22, sv, height=.38, color="#6d2343")
        ax.barh(y - .22, bv, height=.38, color=GOLD)
        ax.text(sv + m * .015, y + .22, hu("{:.2f}", sv), va="center", fontsize=9.5, color=DIM, fontweight="bold")
        ax.text(bv + m * .015, y - .22, hu("{:.2f}", bv), va="center", fontsize=9.5, color=GOLD, fontweight="bold")
        ax.text(-m * .02, y + .22, sl, ha="right", va="center", fontsize=9.5, color=DIM)
        ax.text(-m * .02, y - .22, bl, ha="right", va="center", fontsize=10, color=TEXT, fontweight="bold")
    ax.set_xlim(0, m * 1.18)
    ax.set_ylim(0.5, (n + 0.7) * 1.25)
    ax.set_yticks([])
    ax.set_xlabel("xG + xA (raw match totals)", fontsize=10, color=DIM)
    legend(ax, [("Starter taken off", "#6d2343"), ("Substitute who replaced him", GOLD)], loc="lower right", fontsize=9)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def team_heatmaps(home_pts, away_pts, path, line1, line2, data=None, data_path=None):
    from scipy.stats import gaussian_kde
    from matplotlib.colors import LinearSegmentedColormap
    fig = new_fig(12, 10.4)
    top = header(fig, line1, line2)
    axes = [fig.add_axes([0.03, 0.075, 0.46, top - 0.13]), fig.add_axes([0.51, 0.075, 0.46, top - 0.13])]
    for ax, pts, col, ttl in ((axes[0], home_pts, BARCA, "Barcelona"), (axes[1], away_pts, OPP, "Celta Vigo")):
        ax.set_facecolor(BG_A)
        X = np.array([(100 - p["y"]) * W / 100 for p in pts])
        Y = np.array([p["x"] * L / 100 for p in pts])
        kde = gaussian_kde(np.vstack([X, Y]), bw_method=0.18)
        gx, gy = np.mgrid[0:W:140j, 0:L:210j]
        z = kde(np.vstack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
        cmap = LinearSegmentedColormap.from_list("t", [BG_A, col, "#ffffff"])
        ax.contourf(gx, gy, z, levels=14, cmap=cmap, alpha=.95, zorder=1)
        pitch_v(ax, lc="#4a5870", pad=4)
        ax.text(W / 2, L + 5.2, f"{ttl} · {len(pts)} heatmap points", ha="center", va="bottom", fontsize=11.5,
                fontweight="bold", color=BARCA_TXT if col == BARCA else col)
        ax.set_ylim(-4, L + 11)
        ax.text(W + 2.5, L / 2, "attack ↑", rotation=90, ha="left", va="center", fontsize=8.5, color=DIM)
        ax.set_xlim(-4, W + 6)
    fig.text(0.5, 0.045, "Outfield players' heatmap points, all 90 minutes · both teams attack upward",
             ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ═════════════════════════════════════════════════════════════════════════════
# Scout-report additions (11 Dec 2026)
# ═════════════════════════════════════════════════════════════════════════════
SUBJ = BARCA          # the scouted player (subject of the piece)
SUBJ_TXT = BARCA_TXT
JESUS = "#8a8a8a"     # design_system.md: anyone else
RAPH = "#E8B000"      # design_system.md: Raphinha
POOL = "#3b4656"      # background pool marks
BAND = "#6f86a3"      # age-band marks


def funnel(stages, path, line1, line2, data=None, data_path=None, note=None):
    """stages: [(count, label)] widest first."""
    fig = new_fig(11, 6.6)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.05, 0.12, 0.90, top - 0.17])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(stages)
    m = max(c for c, _ in stages)
    ax.set_xlim(-1.05, 1.05); ax.set_ylim(-0.6, n - 0.2)
    for i, (c, lbl) in enumerate(stages):
        y = n - 1 - i
        w = max(c / m, 0.004)
        col = SUBJ if i == n - 1 else ("#6d2343" if i == n - 2 else "#2b3a52")
        ax.barh(y, w * 0.48 * 2, left=-w * 0.48 - 0.52, height=0.72, color=col)
        ax.text(-0.52 if w > 0.2 else -0.52 + w * 0.48 + 0.02, y, f"{c:,}", ha="center" if w > 0.2 else "left", va="center", fontsize=15, fontweight="bold", color=TEXT)
        ax.text(0.0, y, textwrap.fill(lbl, 46), ha="left", va="center", fontsize=10.5, color=DIM, linespacing=1.2)
    if note:
        fig.text(0.5, 0.055, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def scatter_pool(bg, mid, hi, path, line1, line2, xlabel, ylabel, data=None, data_path=None,
                 legend_entries=None, medians=None, note=None, xlim=None, ylim=None, size=(11.5, 9.0),
                 xlog=False, offsets=None, quad=None, legend_loc="lower right"):
    """bg/mid: [(x, y)] background and middle layers; hi: [(x, y, label, colour)]
    labelled marks. medians: (mx, my) dashed reference lines."""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.10, 0.155 if note else 0.11, 0.86, top - (0.215 if note else 0.17)])
    style_ax(ax, grid_axis="both")
    ax.spines["left"].set_visible(True); ax.spines["left"].set_color(BORDER)
    if xlog:
        ax.set_xscale("log")
        from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
        tk = [0.25, 0.5, 1, 2, 5, 10, 20, 50]
        ax.xaxis.set_major_locator(FixedLocator(tk))
        ax.xaxis.set_major_formatter(FixedFormatter([f"{t:g}" for t in tk]))
        ax.xaxis.set_minor_locator(NullLocator())
    if bg:
        ax.scatter([p[0] for p in bg], [p[1] for p in bg], s=34, color=POOL, alpha=.85, zorder=2, lw=0)
    if mid:
        ax.scatter([p[0] for p in mid], [p[1] for p in mid], s=60, color=BAND, alpha=.9, zorder=3, lw=0)
    for x, y, lbl, c in hi:
        ax.scatter([x], [y], s=150, color=c, edgecolor="white", lw=1.2, zorder=6)
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)
    if medians:
        mx, my = medians
        if mx is not None:
            ax.axvline(mx, color=FAINT, ls="--", lw=1, zorder=1)
        if my is not None:
            ax.axhline(my, color=FAINT, ls="--", lw=1, zorder=1)
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    if xlog:
        offs = offsets or [(1.12, 0), (1 / 1.12, 0), (1.0, (y1 - y0) * 0.035), (1.0, -(y1 - y0) * 0.035)]
        items = []
        fig.canvas.draw(); r = fig.canvas.get_renderer()
        placed = []
        from matplotlib.transforms import Bbox
        for x, y, lbl, c in hi:
            px, py = ax.transData.transform((x, y)); rp = fig.dpi * 0.07
            placed.append(Bbox([[px - rp, py - rp], [px + rp, py + rp]]))
        for x, y, lbl, c in hi:
            for fx, dy in offs:
                ha = "left" if fx > 1 else ("right" if fx < 1 else "center")
                va = "center" if dy == 0 else ("bottom" if dy > 0 else "top")
                t = ax.text(x * fx, y + dy, lbl, ha=ha, va=va, fontsize=9.5, fontweight="bold",
                            color=SUBJ_TXT if c == SUBJ else TEXT, zorder=12)
                b = t.get_window_extent(r)
                if all(_ov(b, q) == 0 for q in placed):
                    placed.append(b); break
                t.remove()
            else:
                t = ax.text(x * offs[0][0], y, lbl, ha="left", va="center", fontsize=9.5, fontweight="bold",
                            color=SUBJ_TXT if c == SUBJ else TEXT, zorder=12)
    else:
        dx, dy = (x1 - x0) * 0.018, (y1 - y0) * 0.035
        offs = offsets or [(dx, 0), (-dx, 0), (dx, dy), (dx, -dy), (-dx, dy), (-dx, -dy), (0, dy * 1.6), (0, -dy * 1.6),
                           (dx * 2, dy * 2), (-dx * 2, -dy * 2), (dx * 2, -dy * 2), (-dx * 2, dy * 2)]
        place_labels(ax, [(x, y, l, SUBJ_TXT if c == SUBJ else TEXT) for x, y, l, c in hi], fontsize=9.5,
                     avoid_pts=[(h[0], h[1]) for h in hi] + list(mid or []), r_px=fig.dpi * 0.06, offsets=offs)
    if quad:
        for (tx, ty, t, ha, va) in quad:
            ax.text(tx, ty, t, transform=ax.transAxes, ha=ha, va=va, fontsize=9.5, style="italic", color=FAINT)
    ax.set_xlabel(xlabel, fontsize=11, color=DIM)
    ax.set_ylabel(ylabel, fontsize=11, color=DIM)
    if legend_entries:
        legend(ax, legend_entries, loc=legend_loc, marker=True, fontsize=9)
    if note:
        fig.text(0.5, 0.04, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def _kde(xs, ys, gx, gy, bw):
    z = np.zeros_like(gx)
    for x, y in zip(xs, ys):
        z += np.exp(-(((gx - x) ** 2) + ((gy - y) ** 2)) / (2 * bw ** 2))
    return z


def heatmap_pair(panels, path, line1, line2, data=None, data_path=None, note=None):
    """panels: [(title, points[{x,y,count}], colour)]; x 0-100 towards the
    opponent goal, y 0-100 across. Gaussian smoothing (numpy), bandwidth 4.5 m."""
    from matplotlib.colors import LinearSegmentedColormap
    fig = new_fig(12, 10.4)
    top = header(fig, line1, line2)
    axes = [fig.add_axes([0.03, 0.085, 0.46, top - 0.14]), fig.add_axes([0.51, 0.085, 0.46, top - 0.14])]
    for ax, (ttl, pts, col) in zip(axes, panels):
        ax.set_facecolor(BG_A)
        xs, ys = [], []
        for p in pts:
            for _ in range(int(p.get("count", 1))):
                xs.append((100 - p["y"]) * W / 100)
                ys.append(p["x"] * L / 100)
        gx, gy = np.mgrid[0:W:136j, 0:L:210j]
        z = _kde(xs, ys, gx, gy, 4.5)
        cmap = LinearSegmentedColormap.from_list("t", [BG_A, col, "#ffffff"])
        ax.contourf(gx, gy, z, levels=14, cmap=cmap, alpha=.95, zorder=1)
        pitch_v(ax, lc="#4a5870", pad=4)
        ax.text(W / 2, L + 5.2, ttl, ha="center", va="bottom", fontsize=11.5, fontweight="bold",
                color=SUBJ_TXT if col == SUBJ else TEXT)
        ax.set_ylim(-4, L + 11)
        ax.text(W + 2.5, L / 2, "attack ↑", rotation=90, ha="left", va="center", fontsize=8.5, color=DIM)
        ax.set_xlim(-4, W + 6)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def finishing(bars, outcomes, zones, path, line1, line2, data=None, data_path=None, note=None):
    """bars: [(label, value, colour)] goals / xG / xGOT; outcomes and zones:
    [(label, count, colour)] stacked shot breakdowns."""
    fig = new_fig(12, 7.4)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.07, 0.14, 0.36, top - 0.22])
    style_ax(ax, grid_axis="y")
    ax.spines["left"].set_visible(False)
    m = max(b[1] for b in bars)
    for i, (lbl, v, c) in enumerate(bars):
        ax.bar(i, v, width=0.62, color=c)
        ax.text(i, v + m * 0.025, hu("{:.2f}", v) if abs(v - round(v)) > 1e-9 else f"{v:g}", ha="center", va="bottom",
                fontsize=12, fontweight="bold", color=SUBJ_TXT if c == SUBJ else (TEXT if c != GOLD else GOLD))
    ax.set_xticks(range(len(bars))); ax.set_xticklabels([b[0] for b in bars], fontsize=10, color=DIM)
    ax.set_ylim(0, m * 1.2); ax.set_xlim(-0.6, len(bars) - 0.4)
    ax.set_title("Goals against the chances", fontsize=11.5, fontweight="bold", color=TEXT, pad=10)
    bx = fig.add_axes([0.52, 0.14, 0.44, top - 0.22])
    bx.set_facecolor(BG_A); bx.axis("off")
    bx.set_xlim(-0.02, 1.02); bx.set_ylim(0, 3.1)
    bx.text(0.5, 3.0, "Where the shots went", ha="center", va="top", fontsize=11.5, fontweight="bold", color=TEXT)
    for yrow, (rows, ttl) in zip((1.95, 0.75), ((outcomes, "Outcome"), (zones, "Location"))):
        tot = sum(r[1] for r in rows)
        x = 0.0
        bx.text(0.0, yrow + 0.42, f"{ttl} · {tot} shots", ha="left", va="bottom", fontsize=9.5, color=DIM)
        for lbl, cnt, c in rows:
            w = cnt / tot
            bx.barh(yrow, w, left=x, height=0.5, color=c, edgecolor=BG_A, lw=1.5)
            bx.text(x + w / 2, yrow, str(cnt), ha="center", va="center", fontsize=11, fontweight="bold", color=TEXT)
            bx.text(x + w / 2, yrow - 0.33, lbl, ha="center", va="top", fontsize=8.6, color=DIM)
            x += w
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def rating_bars(rows, path, line1, line2, mean=None, data=None, data_path=None, note=None):
    """rows: [(xlabel, rating, result_char)] in date order."""
    fig = new_fig(13, 6.8)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.06, 0.25, 0.92, top - 0.31])
    style_ax(ax, grid_axis="y")
    for i, (lbl, v, res) in enumerate(rows):
        c = SUBJ if v >= 8 else ("#6d2343" if v >= 7 else "#3b4656")
        ax.bar(i, v - 5, bottom=5, width=0.7, color=c)
        ax.text(i, v + 0.06, hu("{:.1f}", v), ha="center", va="bottom", fontsize=9.5, fontweight="bold",
                color=SUBJ_TXT if v >= 8 else DIM)
    if mean is not None:
        ax.axhline(mean, color=GOLD, ls="--", lw=1.2)
        ax.text(len(rows) - 0.4, mean + 0.05, "season average " + hu("{:.2f}", mean), ha="right", va="bottom",
                fontsize=9, color=GOLD)
    ax.set_xlim(-0.6, len(rows) - 0.4); ax.set_ylim(5, 9.6)
    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels([r[0] for r in rows], fontsize=8.2, color=DIM, rotation=0, linespacing=1.15)
    ax.set_ylabel("Match rating", fontsize=10, color=DIM)
    legend(ax, [("8.0 and above", SUBJ), ("7.0-7.9", "#6d2343"), ("Below 7.0", "#3b4656")], loc="upper left", fontsize=8.5, ncol=3)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def triple_bars(rows, names, colors, path, line1, line2, data=None, data_path=None, note=None, size=(12, 10)):
    """rows: [(metric, [v1, v2, v3], fmt)]; each row normalised to its max."""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.25, 0.10, 0.68, top - 0.19])
    style_ax(ax, grid_axis=None)
    n = len(rows); k = len(names)
    h = 0.24
    for i, (lbl, vals, fmt) in enumerate(rows):
        y = n - i
        m = max(vals) or 1
        for j, v in enumerate(vals):
            yy = y + (1 - j) * (h + 0.03)
            ax.barh(yy, v / m * 100, height=h, color=colors[j])
            tc = SUBJ_TXT if colors[j] == SUBJ else colors[j]
            ax.text(v / m * 100 + 1.2, yy, hu(fmt, v), va="center", fontsize=9.5, fontweight="bold", color=tc)
        ax.text(-2, y, lbl, ha="right", va="center", fontsize=10.5, color=TEXT)
    ax.set_xlim(0, 118); ax.set_ylim(0.4, n + 1.1)
    ax.set_yticks([]); ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    legend(ax, list(zip(names, colors)), loc="lower left", fontsize=9.5, ncol=3, bbox_to_anchor=(0, 1.0))
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def pct_bars(rows, path, line1, line2, data=None, data_path=None, note=None, size=(12, 7.6)):
    """rows: [(metric, display_value, percentile)] single player against a pool."""
    fig = new_fig(*size)
    top = header(fig, line1, line2)
    ax = fig.add_axes([0.30, 0.13, 0.62, top - 0.19])
    style_ax(ax, grid_axis="x")
    n = len(rows)
    for i, (lbl, disp, pct) in enumerate(rows):
        y = n - 1 - i
        c = BARCA if pct >= 70 else ("#0057B8" if pct >= 50 else ("#55606e" if pct >= 20 else "#e63946"))
        ax.barh(y, 100, height=0.6, color="#1a2434")
        ax.barh(y, max(pct, 1.5), height=0.6, color=c)
        ax.text(max(pct, 1.5) + 1.5, y, f"{pct:.0f}", va="center", fontsize=10.5, fontweight="bold", color=TEXT)
        ax.text(-2, y, f"{lbl}", ha="right", va="center", fontsize=10.2, color=TEXT)
        ax.text(-2, y - 0.3, disp, ha="right", va="top", fontsize=8.6, color=DIM)
    ax.axvline(50, color=FAINT, ls="--", lw=1)
    ax.set_xlim(0, 112); ax.set_ylim(-0.8, n - 0.2)
    ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Percentile in the comparison pool (higher = better for him)", fontsize=10, color=DIM)
    if note:
        fig.text(0.5, 0.04, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)
