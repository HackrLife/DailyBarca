"""Chart functions copied from the Barcelona v Manchester City preview (12/2026) and
adapted for Málaga v Barcelona: the opponent colour is the house OPP blue (#4a7fb5)
with a lighter tint for text, and the predicted-XI chart no longer credits an outlet. Every function renders prepared numbers, validates with the house
validator, and saves at 300 dpi with a solid facecolor."""
import numpy as np
import matplotlib
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D
import pv
from pv import (new_fig, header, footer, save, legend, style_ax, place_labels, pitch_v, pitch_h, hu,
                BG_A, BARCA, BARCA_TXT, GOLD, TEXT, DIM, FAINT, CARD_BG, CARD_ALT, BORDER, L, W)

CITY = "#7fb0e0"        # opponent text tint (lighter OPP), readable on #0d1117
CITY_DK = "#4a7fb5"     # house OPP
WIN, DRAW, LOSS = "#2e8b57", "#8a97a6", "#c0392b"
GREY = "#55606e"


def _sz(size, default):
    return size or default


# 01 ─ league-phase table snapshot
def ucl_table(rows, path, line1, line2, sub, size=None, data=None, data_path=None, note=None):
    w, h = _sz(size, (11, 8.6))
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.04, 0.10, 0.92, top - 0.14])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(rows)
    cols = [("Pos", 0.04, "center"), ("Team", 0.09, "left"), ("P", 0.50, "center"), ("W", 0.57, "center"),
            ("D", 0.64, "center"), ("L", 0.71, "center"), ("GF", 0.78, "center"), ("GA", 0.85, "center"),
            ("GD", 0.92, "center"), ("Pts", 0.985, "center")]
    ax.set_xlim(0, 1.02); ax.set_ylim(-0.6, n + 0.9)
    fs = 12 if h > 7 else 10.5
    for lbl, x, ha in cols:
        ax.text(x, n + 0.25, lbl, ha=ha, va="center", fontsize=fs - 1.5, color=DIM, fontweight="bold")
    for i, r in enumerate(rows):
        y = n - 1 - i
        hl = r.get("hl")
        fc = "#3a0d22" if hl == "barca" else ("#12324a" if hl == "city" else (CARD_BG if i % 2 == 0 else BG_A))
        ax.add_patch(Rectangle((0.0, y - 0.42), 1.02, 0.84, fc=fc, ec="none"))
        col = BARCA_TXT if hl == "barca" else (CITY if hl == "city" else TEXT)
        vals = [r["pos"], r["team"], r["p"], r["w"], r["d"], r["l"], r["gf"], r["ga"], r["gd"], r["pts"]]
        for (lbl, x, ha), v in zip(cols, vals):
            ax.text(x, y, str(v), ha=ha, va="center", fontsize=fs, color=col if hl else (TEXT if lbl in ("Team", "Pts") else DIM),
                    fontweight="bold" if (hl or lbl == "Pts") else "normal")
        if r["pos"] == 8:
            ax.plot([0, 1.02], [y - 0.5, y - 0.5], color=GOLD, lw=1.6, ls="--")
    if note:
        fig.text(0.5, 0.055, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 02 ─ form strips
def form_strips(teams, path, line1, line2, sub, data=None, data_path=None, note=None):
    fig = new_fig(13, 6.6)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.02, 0.10, 0.96, top - 0.13])
    ax.set_facecolor(BG_A); ax.axis("off")
    ax.set_xlim(-0.05, 10.05); ax.set_ylim(-0.1, 2.75)
    for ti, (name, col, games, summary) in enumerate(teams):
        y = 1.45 - ti * 1.42
        ax.text(0.05, y + 1.07, name, ha="left", va="center", fontsize=13, fontweight="bold", color=col)
        ax.text(9.95, y + 1.07, summary, ha="right", va="center", fontsize=9.5, color=DIM)
        for gi, g in enumerate(games):
            x = gi
            c = WIN if g["res"] == "W" else (DRAW if g["res"] == "D" else LOSS)
            ax.add_patch(FancyBboxPatch((x + 0.04, y + 0.02), 0.92, 0.86, boxstyle="round,pad=0.0,rounding_size=0.06",
                                        fc=CARD_BG, ec=c, lw=2))
            ax.add_patch(Rectangle((x + 0.04, y + 0.70), 0.92, 0.18, fc=c, ec="none"))
            ax.text(x + 0.5, y + 0.79, g["res"] + "  " + g["date"], ha="center", va="center", fontsize=8.2, fontweight="bold", color="white")
            ax.text(x + 0.5, y + 0.52, g["score"], ha="center", va="center", fontsize=11.5, fontweight="bold", color=TEXT)
            ax.text(x + 0.5, y + 0.31, g["opp"], ha="center", va="center", fontsize=8, color=TEXT)
            ax.text(x + 0.5, y + 0.13, g["comp"], ha="center", va="center", fontsize=7.6, color=DIM)
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 03 ─ domestic season card (butterfly, per row normalised)
def butterfly(rows, path, line1, line2, sub, left, right, data=None, data_path=None, note=None, size=(11.5, 9.6)):
    """rows: [(label, a, b, fmt, a_rank_txt, b_rank_txt)]"""
    fig = new_fig(*size)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.04, 0.12, 0.92, top - 0.15])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(rows)
    ax.set_xlim(-1.32, 1.32); ax.set_ylim(-0.6, n + 0.5)
    ax.text(-0.66, n - 0.1, left, ha="center", fontsize=12, fontweight="bold", color=BARCA_TXT)
    ax.text(0.66, n - 0.1, right, ha="center", fontsize=12, fontweight="bold", color=CITY)
    for i, (lbl, a, b, fmt, ra, rb) in enumerate(rows):
        y = n - 1 - i
        m = max(a, b) or 1
        ax.barh(y, -a / m * 0.78, left=-0.24, height=0.52, color=BARCA)
        ax.barh(y, b / m * 0.78, left=0.24, height=0.52, color=CITY_DK)
        ax.text(0, y + (0.13 if (ra or rb) else 0), lbl, ha="center", va="center", fontsize=9.3, color=DIM)
        if ra or rb:
            ax.text(0, y - 0.2, f"{ra or '-'}  ·  {rb or '-'}", ha="center", va="center", fontsize=7.8, color=FAINT)
        ax.text(-0.24 - a / m * 0.78 - 0.03, y, hu(fmt, a), ha="right", va="center", fontsize=11.5, fontweight="bold", color=BARCA_TXT)
        ax.text(0.24 + b / m * 0.78 + 0.03, y, hu(fmt, b), ha="left", va="center", fontsize=11.5, fontweight="bold", color=CITY)
    if note:
        fig.text(0.5, 0.06, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 04 ─ goal timing, two panels
def goal_timing(panels, path, line1, line2, sub, data=None, data_path=None, note=None, size=(12.5, 7.2), ylim=(-10.8, 16.5)):
    fig = new_fig(*size)
    top = header(fig, line1, line2, sub=sub)
    for pi, (ttl, col, bins) in enumerate(panels):
        ax = fig.add_axes([0.07 + pi * 0.475, 0.16, 0.42, top - 0.25])
        style_ax(ax, grid_axis="y")
        xs = np.arange(len(bins))
        sc = [b["scored"] for b in bins]; cn = [b["conceded"] for b in bins]
        ax.bar(xs, sc, color=col, width=0.66)
        ax.bar(xs, [-c for c in cn], color=GREY, width=0.66)
        for x, s, c in zip(xs, sc, cn):
            ax.text(x, s + 0.4, str(s), ha="center", va="bottom", fontsize=10, fontweight="bold", color=TEXT)
            ax.text(x, -c - 0.4, str(c), ha="center", va="top", fontsize=10, fontweight="bold", color=DIM)
        ax.axhline(0, color=BORDER, lw=1)
        ax.set_xticks(xs); ax.set_xticklabels([b["minutes"] for b in bins], fontsize=9, color=DIM)
        ax.set_ylim(*ylim); ax.set_yticks([])
        ax.set_title(ttl, fontsize=11.5, fontweight="bold", color=BARCA_TXT if col == BARCA else CITY, pad=8)
        ax.text(-0.45, ylim[1] - 1.3, "scored ↑", fontsize=8.5, color=DIM)
        ax.text(-0.45, ylim[0] + 0.5, "conceded ↓", fontsize=8.5, color=DIM)
        ax.set_xlabel("Minute block", fontsize=9.5, color=DIM)
    if note:
        fig.text(0.5, 0.04, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 05 ─ City's last three: xG for and against
def last3_xg(games, path, line1, line2, sub, size=None, data=None, data_path=None, note=None):
    w, h = _sz(size, (11.5, 7.6))
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.07, 0.20, 0.90, top - 0.27])
    style_ax(ax, grid_axis="y")
    xs = np.arange(len(games))
    a = [g["city_xg"] for g in games]; b = [g["opp_xg"] for g in games]
    ax.bar(xs - 0.19, a, width=0.36, color=CITY_DK, edgecolor=CITY, lw=1.2)
    ax.bar(xs + 0.19, b, width=0.36, color=GREY)
    for x, va, vb in zip(xs, a, b):
        ax.text(x - 0.19, va + 0.05, hu("{:.2f}", va), ha="center", va="bottom", fontsize=11, fontweight="bold", color=CITY)
        ax.text(x + 0.19, vb + 0.05, hu("{:.2f}", vb), ha="center", va="bottom", fontsize=11, fontweight="bold", color=DIM)
    ax.set_xticks(xs)
    ax.set_xticklabels([g["label"] for g in games], fontsize=10, color=TEXT, linespacing=1.3)
    ax.set_ylim(0, 3.0); ax.set_yticks([0, 1, 2, 3])
    ax.set_ylabel("Expected goals (xG)", fontsize=10, color=DIM)
    legend(ax, [("Manchester City xG", CITY_DK), ("Opponent xG", GREY)], loc="upper right", fontsize=9)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 06 ─ one team's average positions, vertical pitch
def avg_shape(pts, path, line1, line2, sub, data=None, data_path=None, note=None):
    fig = new_fig(9, 11.2)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.10, 0.08, 0.80, top - 0.12])
    ax.set_facecolor(BG_A)
    pitch_v(ax, pad=4)
    items = []
    placed = []
    for p in sorted(pts, key=lambda q: not q["starter"]):
        X, Y = (100 - p["y"]) * W / 100, p["x"] * L / 100
        for (qx, qy) in placed:
            if abs(X - qx) < 3.6 and abs(Y - qy) < 3.6:   # markers would overlap: nudge sideways
                X = qx + (3.8 if X >= qx else -3.8)
        placed.append((X, Y))
        if p["starter"]:
            ax.scatter([X], [Y], s=520, color=CITY_DK, edgecolor=CITY, lw=1.6, zorder=8)
        else:
            ax.scatter([X], [Y], s=360, facecolor=BG_A, edgecolor=GREY, lw=2.0, zorder=7)
        ax.text(X, Y, str(p["shirt"]), ha="center", va="center", fontsize=8.5, fontweight="bold", color=TEXT, zorder=9)
        items.append((X, Y, p["label"], TEXT if p["starter"] else DIM))
    place_labels(ax, items, fontsize=8.8, avoid_pts=[(i[0], i[1]) for i in items], r_px=fig.dpi * 0.15,
                 offsets=[(0, -3.6), (0, 3.6), (4.4, 0), (-4.4, 0), (0, -6.6), (0, 6.6),
                          (5, -3.8), (-5, -3.8), (5, 3.8), (-5, 3.8), (0, -9), (0, 9)])
    ax.text(W + 2.6, L * 0.3, "attack ↑", rotation=90, ha="left", va="center", fontsize=9, color=DIM)
    ax.set_xlim(-4, W + 6)
    if note:
        fig.text(0.5, 0.035, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 07 ─ aggregated shot map, half pitch, attacking up
def shots_half(shots, groups, path, line1, line2, sub, data=None, data_path=None, note=None):
    fig = new_fig(10, 10)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.06, 0.17, 0.88, top - 0.19])
    ax.set_facecolor(BG_A)
    pitch_v(ax, half=True, pad=3)
    for s in shots:
        col = groups[s["group"]][0]
        sz = 70 + s["xg"] * 1400
        if s["goal"]:
            ax.scatter([s["X"]], [s["Y"]], s=sz, color=col, edgecolor="white", lw=2.0, zorder=7)
        else:
            ax.scatter([s["X"]], [s["Y"]], s=sz, facecolor="none", edgecolor=col, lw=1.7, zorder=6, alpha=.95)
    ax.set_ylim(L / 2 - 3, L + 3)
    hs = [Line2D([0], [0], marker="o", ls="", markerfacecolor="none", markeredgecolor=c, markeredgewidth=2, markersize=10, label=lbl)
          for g, (c, lbl) in groups.items()]
    hs.append(Line2D([0], [0], marker="o", ls="", markerfacecolor="#888", markeredgecolor="white", markersize=10, label="Filled = goal"))
    fig.legend(handles=hs, loc="lower center", ncol=4, fontsize=9, facecolor=CARD_BG, edgecolor=BORDER, labelcolor=TEXT,
               bbox_to_anchor=(0.5, 0.085))
    if note:
        fig.text(0.5, 0.055, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 08 / 13 ─ paired per-90 bars, two series, values printed raw
def paired(rows, path, line1, line2, sub, labels, colors=(CITY_DK, GREY), vcols=(CITY, DIM), data=None, data_path=None,
           note=None, size=(11.5, 9.2)):
    """rows: [(label, a, b, fmt)] normalised to the larger value in each row."""
    fig = new_fig(*size)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.27, 0.13, 0.66, top - 0.18])
    style_ax(ax, grid_axis=None)
    n = len(rows)
    for i, (lbl, a, b, fmt) in enumerate(rows):
        y = n - i
        m = max(a, b) or 1
        ax.barh(y + .19, a / m * 100, height=.34, color=colors[0])
        ax.barh(y - .19, b / m * 100, height=.34, color=colors[1])
        ax.text(a / m * 100 + 1.5, y + .19, hu(fmt, a), va="center", fontsize=10.5, fontweight="bold", color=vcols[0])
        ax.text(b / m * 100 + 1.5, y - .19, hu(fmt, b), va="center", fontsize=10.5, fontweight="bold", color=vcols[1])
        ax.text(-2.5, y, lbl, ha="right", va="center", fontsize=10.5, color=TEXT)
    ax.set_xlim(0, 118); ax.set_ylim(0.35, n + 1.3)
    ax.set_yticks([]); ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    legend(ax, list(zip(labels, colors)), loc="upper right", fontsize=9.5)
    if note:
        fig.text(0.5, 0.06, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 09 ─ creators v finishers scatter
def scatter_xg_xa(players, path, line1, line2, sub, data=None, data_path=None, note=None):
    fig = new_fig(11, 9.2)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.10, 0.13, 0.85, top - 0.18])
    style_ax(ax, grid_axis="both")
    ax.spines["left"].set_visible(True); ax.spines["left"].set_color(BORDER)
    items = []
    for p in players:
        ax.scatter([p["xa90"]], [p["xg90"]], s=60 + p["mins"] / 4, color=CITY_DK, edgecolor=CITY, lw=1.5, zorder=5)
        items.append((p["xa90"], p["xg90"], p["label"], TEXT))
    ax.set_xlim(0, 0.36); ax.set_ylim(0, 0.80)
    place_labels(ax, items, fontsize=9.5, avoid_pts=[(i[0], i[1]) for i in items], r_px=fig.dpi * 0.12,
                 offsets=[(0.012, 0.0), (-0.012, 0.0), (0, 0.035), (0, -0.035), (0.012, 0.03), (0.012, -0.03), (-0.012, 0.03), (-0.012, -0.03)])
    for x, y, t, ha, va in ((0.01, 0.985, "Finisher", "left", "top"), (0.99, 0.015, "Creator", "right", "bottom")):
        ax.text(x, y, t, transform=ax.transAxes, ha=ha, va=va, fontsize=9.5, style="italic", color=FAINT)
    ax.set_xlabel("Expected assists (xA) per 90", fontsize=11, color=DIM)
    ax.set_ylabel("Expected goals (xG) per 90", fontsize=11, color=DIM)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 10 ─ matrix: reuse pv.matrix but with custom subtitle
def matrix(rows, cols, vals, disp, path, line1, line2, sub, data=None, data_path=None, note=None, size=(13, 6.8), invert=()):
    old = pv.SUB
    pv.SUB = sub
    try:
        import importlib
        return pv.matrix(rows, cols, vals, disp, path, line1, line2, data=data, data_path=data_path, note=note, size=size, invert=invert)
    finally:
        pv.SUB = old


# 11 ─ head-to-head strip
def h2h_strip(games, records, path, line1, line2, sub, data=None, data_path=None, note=None):
    fig = new_fig(13, 6.4)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.02, 0.24, 0.96, top - 0.28])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(games)
    ax.set_xlim(-0.05, n + 0.05); ax.set_ylim(0, 1.05)
    for i, g in enumerate(games):
        c = BARCA if g["res"] == "Barça" else (CITY_DK if g["res"] in ("City", "Zaragoza") else DRAW)
        fr = g["friendly"]
        ax.add_patch(FancyBboxPatch((i + 0.05, 0.05), 0.9, 0.9, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=CARD_BG, ec=c, lw=2.2, ls="--" if fr else "-"))
        ax.add_patch(Rectangle((i + 0.05, 0.75), 0.9, 0.2, fc=c, ec="none", alpha=0.45 if fr else 1))
        ax.text(i + 0.5, 0.85, g["date"], ha="center", va="center", fontsize=8.6, fontweight="bold", color="white")
        ax.text(i + 0.5, 0.62, g["home"], ha="center", va="center", fontsize=8.6, color=TEXT)
        ax.text(i + 0.5, 0.47, g["score"], ha="center", va="center", fontsize=14, fontweight="bold", color=TEXT)
        ax.text(i + 0.5, 0.32, g["away"], ha="center", va="center", fontsize=8.6, color=TEXT)
        ax.text(i + 0.5, 0.15, g["comp"], ha="center", va="center", fontsize=7.8, color=DIM if not fr else FAINT)
    y = 0.165
    for t, col in records:
        fig.text(0.5, y, t, ha="center", fontsize=11, fontweight="bold", color=col)
        y -= 0.045
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# 12 ─ twin profiles: two players' own per-90 panels
def twin_profiles(panels, path, line1, line2, sub, data=None, data_path=None, note=None, size=(12.5, 8.2)):
    """panels: [(title, colour, [(label, value, fmt)], pct_line)]. Per-90 rows are bars scaled to the panel's
    largest per-90 value; the percentage measure is printed as text under the panel, not drawn on the same scale."""
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    for pi, (ttl, col, rows, pct_line) in enumerate(panels):
        ax = fig.add_axes([0.03 + pi * 0.5, 0.16, 0.44, top - 0.24])
        ax.set_facecolor(BG_A); ax.axis("off")
        n = len(rows)
        ax.set_xlim(0, 1); ax.set_ylim(-1.3, n + 0.4)
        tc = BARCA_TXT if col == BARCA else CITY
        ax.text(0.5, n - 0.05, ttl, ha="center", va="center", fontsize=12.5, fontweight="bold", color=tc)
        m = max(r[1] for r in rows) or 1
        for i, (lbl, v, fmt) in enumerate(rows):
            y = n - 1 - i
            ax.add_patch(Rectangle((0.42, y - 0.24), 0.46, 0.48, fc=CARD_BG, ec="none"))
            ax.add_patch(Rectangle((0.42, y - 0.24), 0.46 * v / m, 0.48, fc=col, ec="none"))
            ax.text(0.40, y, lbl, ha="right", va="center", fontsize=9.6, color=TEXT)
            ax.text(0.895, y, hu(fmt, v), ha="left", va="center", fontsize=10.5, fontweight="bold", color=tc)
        ax.plot([0.05, 0.95], [-0.55, -0.55], color=BORDER, lw=1)
        ax.text(0.5, -1.0, pct_line, ha="center", va="center", fontsize=10.5, fontweight="bold", color=tc)
    if note:
        fig.text(0.5, 0.055, note, ha="center", fontsize=8.8, color=DIM, linespacing=1.4)
    footer(fig)
    return save(fig, path, data, data_path)


# 14 ─ predicted XIs on one pitch
def predicted_xis(home, away, path, line1, line2, sub, size=None, data=None, data_path=None, note=None,
                  home_label="", away_label=""):
    """home/away: [(label, x_along 0-105 own half attacking right, y_across 0-68)] — away mirrored by caller."""
    w, h = _sz(size, (13, 9.2))
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    small = h < 7
    ax = fig.add_axes([0.02, 0.085, 0.96, top - 0.10] if small else [0.03, 0.10, 0.94, top - 0.14])
    ax.set_facecolor(BG_A)
    pitch_h(ax)
    lfs = 7.6 if small else 8.6
    for pts, fc, ec in ((home, BARCA, "white"), (away, CITY_DK, CITY)):
        for lbl, x, y, *opt in pts:
            ax.scatter([x], [y], s=260 if small else 380, color=fc, edgecolor=ec, lw=1.5, zorder=6)
            o = opt[0] if opt else "down"
            if o in ("in_r", "in_l"):
                ax.text(x + (2.6 if o == "in_r" else -2.6), y, lbl, ha="left" if o == "in_r" else "right", va="center", fontsize=lfs,
                        fontweight="bold", color=TEXT, zorder=8, bbox=dict(boxstyle="round,pad=0.15", fc=BG_A, ec="none", alpha=0.75))
                continue
            up = o == "up"
            ax.text(x, y + 3.4 if up else y - 3.4, lbl, ha="center", va="bottom" if up else "top", fontsize=lfs, fontweight="bold", color=TEXT, zorder=8,
                    bbox=dict(boxstyle="round,pad=0.15", fc=BG_A, ec="none", alpha=0.75))
    ax.text(L * 0.25, W + 2.2, home_label, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=BARCA_TXT)
    ax.text(L * 0.75, W + 2.2, away_label, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=CITY)
    ax.set_ylim(-7, W + 7)
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)
