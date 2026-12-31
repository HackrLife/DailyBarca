"""Chart functions added for the Espanyol v Barcelona preview (LaLiga 26/27, round 18).
Built on pv.py / preview_charts.py (copied from the City preview). Same tokens,
same credit/attribution footer, same house validator and 300 dpi solid-facecolor save."""
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D
import pv
from pv import (new_fig, header, footer, save, legend, style_ax, place_labels, pitch_v, pitch_h, hu,
                BG_A, BARCA, BARCA_TXT, GOLD, TEXT, DIM, FAINT, CARD_BG, BORDER, L, W)
from preview_charts import CITY as MAL_TXT, CITY_DK as MAL, GREY, WIN, DRAW, LOSS


def league_table(rows, path, line1, line2, sub, size=(11, 11.6), data=None, data_path=None, note=None):
    """Full 20-team table. rows: dicts pos, team, p, w, d, l, gf, ga, gd, pts, xg, xga, hl, zone."""
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.03, 0.085, 0.94, top - 0.11])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(rows)
    cols = [("Pos", 0.035, "center"), ("Team", 0.08, "left"), ("P", 0.43, "center"), ("W", 0.49, "center"),
            ("D", 0.55, "center"), ("L", 0.61, "center"), ("GF", 0.67, "center"), ("GA", 0.73, "center"),
            ("GD", 0.79, "center"), ("xG", 0.86, "center"), ("xGA", 0.93, "center"), ("Pts", 0.99, "center")]
    ax.set_xlim(0, 1.02); ax.set_ylim(-0.6, n + 0.9)
    fs = 10.5 if h > 8 else 8.6
    for lbl, x, ha in cols:
        ax.text(x, n + 0.2, lbl, ha=ha, va="center", fontsize=fs - 1.2, color=DIM, fontweight="bold")
    for i, r in enumerate(rows):
        y = n - 1 - i
        hl = r.get("hl")
        fc = "#3a0d22" if hl == "barca" else ("#12324a" if hl == "espanyol" else (CARD_BG if i % 2 == 0 else BG_A))
        ax.add_patch(Rectangle((0.0, y - 0.43), 1.02, 0.86, fc=fc, ec="none"))
        col = BARCA_TXT if hl == "barca" else (MAL_TXT if hl == "espanyol" else TEXT)
        vals = [r["pos"], r["team"], r["p"], r["w"], r["d"], r["l"], r["gf"], r["ga"], r["gd"],
                hu("{:.1f}", r["xg"]), hu("{:.1f}", r["xga"]), r["pts"]]
        for (lbl, x, ha), v in zip(cols, vals):
            ax.text(x, y, str(v), ha=ha, va="center", fontsize=fs,
                    color=col if hl else (TEXT if lbl in ("Team", "Pts") else DIM),
                    fontweight="bold" if (hl or lbl == "Pts") else "normal")
        if r.get("zone_top"):
            ax.plot([0, 1.02], [y + 0.5, y + 0.5], color="#c0392b", lw=1.6, ls="--")
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def last3_xg(games, path, line1, line2, sub, size=(11.5, 7.6), data=None, data_path=None, note=None):
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.07, 0.21 if h > 7 else 0.25, 0.90, top - (0.28 if h > 7 else 0.33)])
    style_ax(ax, grid_axis="y")
    xs = np.arange(len(games))
    a = [g["esp_xg"] for g in games]; b = [g["opp_xg"] for g in games]
    ax.bar(xs - 0.19, a, width=0.36, color=MAL, edgecolor=MAL_TXT, lw=1.2)
    ax.bar(xs + 0.19, b, width=0.36, color=GREY)
    for x, va, vb in zip(xs, a, b):
        ax.text(x - 0.19, va + 0.05, hu("{:.2f}", va), ha="center", va="bottom", fontsize=11, fontweight="bold", color=MAL_TXT)
        ax.text(x + 0.19, vb + 0.05, hu("{:.2f}", vb), ha="center", va="bottom", fontsize=11, fontweight="bold", color=DIM)
    ax.set_xticks(xs)
    ax.set_xticklabels([g["label"] for g in games], fontsize=8.8 if h > 7 else 8.0, color=TEXT, linespacing=1.3)
    ax.set_ylim(0, 4.0); ax.set_yticks([0, 1, 2, 3, 4])
    ax.set_ylabel("Expected goals (xG)", fontsize=10, color=DIM)
    legend(ax, [("Espanyol xG", MAL), ("Opponent xG", GREY)], loc="upper right", fontsize=9)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=9, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def shapes_triple(panels, path, line1, line2, sub, data=None, data_path=None, note=None):
    """panels: [(title, [pts])] pts: dict label, x (0-100 along own attack), y (0-100, high = left), shirt, starter.
    Markers carry shirt numbers only; a shirt-number key sits under each pitch (no floating name labels)."""
    fig = new_fig(15, 10.6)
    top = header(fig, line1, line2, sub=sub)
    wpan = 0.305
    for pi, (ttl, pts) in enumerate(panels):
        ax = fig.add_axes([0.02 + pi * (wpan + 0.02), 0.075, wpan, top - 0.105])
        ax.set_facecolor(BG_A)
        pitch_v(ax, pad=3)
        placed = []
        for p in pts:
            X, Y = (100 - p["y"]) * W / 100, p["x"] * L / 100
            for _ in range(3):
                for (qx, qy) in placed:
                    if abs(X - qx) < 5.2 and abs(Y - qy) < 5.2:
                        X = qx + (5.4 if X >= qx else -5.4)
            placed.append((X, Y))
            ax.scatter([X], [Y], s=360, color=MAL, edgecolor=MAL_TXT, lw=1.4, zorder=8)
            ax.text(X, Y, str(p["shirt"]), ha="center", va="center", fontsize=7.8, fontweight="bold", color=TEXT, zorder=9)
        ax.text(W / 2, L + 4.5, ttl, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=MAL_TXT,
                linespacing=1.25)
        key = sorted(pts, key=lambda q: int(q["shirt"]))
        lines = []
        for i in range(0, len(key), 4):
            lines.append("   ".join(f"{q['shirt']} {q['label']}" for q in key[i:i + 4]))
        ax.text(W / 2, -4.5, "\n".join(lines), ha="center", va="top", fontsize=8.2, color=TEXT, linespacing=1.55)
        ax.set_ylim(-24, L + 14)
    if note:
        fig.text(0.5, 0.035, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def shots_two(panels, path, line1, line2, sub, data=None, data_path=None, note=None, size=(13, 8.6)):
    """panels: [(title, colour, text_colour, shots)] shots: dict X, Y (half pitch, attacking up), xg, goal."""
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    for pi, (ttl, col, tcol, shots) in enumerate(panels):
        ax = fig.add_axes([0.03 + pi * 0.49, 0.15, 0.45, top - 0.20])
        ax.set_facecolor(BG_A)
        pitch_v(ax, half=True, pad=2.5)
        for s in shots:
            sz = 50 + s["xg"] * 1100
            if s["goal"]:
                ax.scatter([s["X"]], [s["Y"]], s=sz, color=col, edgecolor=GOLD, lw=2.0, zorder=7)
            else:
                ax.scatter([s["X"]], [s["Y"]], s=sz, facecolor="none", edgecolor=col, lw=1.5, zorder=6, alpha=.95)
        ax.set_ylim(L / 2 - 2.5, L + 9)
        ax.text(W / 2, L + 3.2, ttl, ha="center", va="bottom", fontsize=11, fontweight="bold", color=tcol, linespacing=1.25)
    hs = [Line2D([0], [0], marker="o", ls="", markerfacecolor="none", markeredgecolor=DIM, markeredgewidth=1.6, markersize=10, label="Shot, no goal"),
          Line2D([0], [0], marker="o", ls="", markerfacecolor=DIM, markeredgecolor=GOLD, markeredgewidth=2, markersize=10, label="Goal (gold ring)")]
    fig.legend(handles=hs, loc="lower center", ncol=2, fontsize=9, facecolor=CARD_BG, edgecolor=BORDER, labelcolor=TEXT,
               bbox_to_anchor=(0.5, 0.075))
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def h2h_strip(games, records, path, line1, line2, sub, data=None, data_path=None, note=None, size=(13.5, 6.0)):
    w, h = size
    fig = new_fig(w, h)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.02, 0.27, 0.96, top - 0.31])
    ax.set_facecolor(BG_A); ax.axis("off")
    n = len(games)
    ax.set_xlim(-0.05, n + 0.05); ax.set_ylim(0, 1.05)
    for i, g in enumerate(games):
        c = BARCA if g["res"] == "Barça" else (MAL if g["res"] == "Espanyol" else DRAW)
        ax.add_patch(FancyBboxPatch((i + 0.05, 0.05), 0.9, 0.9, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=CARD_BG, ec=c, lw=2.2))
        ax.add_patch(Rectangle((i + 0.05, 0.75), 0.9, 0.2, fc=c, ec="none"))
        ax.text(i + 0.5, 0.85, g["date"], ha="center", va="center", fontsize=8.2, fontweight="bold", color="#0d1117" if g["res"] == "Draw" else "white")
        ax.text(i + 0.5, 0.62, g["home"], ha="center", va="center", fontsize=8.4, color=TEXT)
        ax.text(i + 0.5, 0.47, g["score"], ha="center", va="center", fontsize=14, fontweight="bold", color=TEXT)
        ax.text(i + 0.5, 0.32, g["away"], ha="center", va="center", fontsize=8.4, color=TEXT)
        ax.text(i + 0.5, 0.15, g["comp"], ha="center", va="center", fontsize=7.8, color=DIM)
    y = 0.19
    for t, col in records:
        fig.text(0.5, y, t, ha="center", fontsize=11, fontweight="bold", color=col)
        y -= 0.05
    if note:
        fig.text(0.5, 0.055, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


def pizza(metrics, path, line1, line2, sub, data=None, data_path=None, centre="", note=""):
    old = pv.SUB
    pv.SUB = sub
    try:
        return pv.pizza(metrics, path, line1, line2, data=data, data_path=data_path, centre=centre, note=note)
    finally:
        pv.SUB = old
