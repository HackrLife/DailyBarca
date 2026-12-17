"""Rodri vs Marc Bernal: chart functions.

Built on fl_charts.py (copied unchanged from the Fermín López profile chart-lib):
same tokens, header, footer, validator, 300 dpi solid #0d1117 saves.

Player colours for this piece (fixed across every chart):
  Rodri        #a50044 (grana; value text in #e0457b where grana is unreadable on dark)
  Marc Bernal  #e8b000 (gold)
Credit "Dev Das · BarcaFutbol · @HackrLife"; attribution "Data: Sofascore", small, #3a3a3a.
"""
from __future__ import annotations

import numpy as np
import matplotlib
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap

import fl_charts as fc
from fl_charts import (new_fig, header, footer, save, legend, style_ax, hu, pitch_v,
                       BG_A, TEXT, DIM, FAINT, CARD_BG, BORDER)

RODRI = "#a50044"
RODRI_TXT = "#e0457b"
BERNAL = "#e8b000"
BERNAL_TXT = "#e8b000"
COL = {"Rodri": RODRI, "Marc Bernal": BERNAL}
TXT = {"Rodri": RODRI_TXT, "Marc Bernal": BERNAL_TXT}
GREY = "#55606e"


# ── 01 lineup strip ──────────────────────────────────────────────────────────
def lineup_strip(matches, path, line1, line2, sub, data=None, data_path=None, note=""):
    """matches: [{label, comp, R:{status,min}, B:{status,min}}] chronological."""
    n = len(matches)
    fig = new_fig(14, 8.4)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.105, 0.34, 0.88, top - 0.39])
    ax.set_facecolor(BG_A)
    rows = [("Rodri", "R"), ("Marc Bernal", "B")]
    for ri, (name, key) in enumerate(rows):
        y = 1 - ri
        c = COL[name]
        for i, m in enumerate(matches):
            s = m[key]
            st = s["status"]
            if st == "started":
                ax.add_patch(Rectangle((i + .05, y + .06), .9, .88, fc=c, ec="none"))
                ax.text(i + .5, y + .5, str(s["min"]), ha="center", va="center", fontsize=10,
                        fontweight="bold", color="#ffffff" if name == "Rodri" else "#111111")
            elif st == "sub on":
                ax.add_patch(Rectangle((i + .05, y + .06), .9, .88, fc=BG_A, ec=c, lw=2.2))
                ax.text(i + .5, y + .5, str(s["min"]), ha="center", va="center", fontsize=10,
                        fontweight="bold", color=TXT[name])
            elif st == "unused substitute":
                ax.add_patch(Rectangle((i + .05, y + .06), .9, .88, fc=CARD_BG, ec=GREY, lw=1, ls=(0, (2, 2))))
                ax.text(i + .5, y + .5, "unused", ha="center", va="center", fontsize=7.5, color=DIM)
            else:
                ax.add_patch(Rectangle((i + .05, y + .06), .9, .88, fc="#0a0d12", ec="#1f2733", lw=.8))
                ax.text(i + .5, y + .5, "out", ha="center", va="center", fontsize=8, color=FAINT)
        ax.text(-.25, y + .5, name, ha="right", va="center", fontsize=12, fontweight="bold", color=TXT[name])
    for i, m in enumerate(matches):
        ax.text(i + .5, -.08, m["label"], ha="right", va="center", rotation=90, fontsize=8.6,
                color=TEXT if m["comp"] == "LaLiga" else "#7fb2e5", rotation_mode="anchor")
    ax.set_xlim(0, n); ax.set_ylim(-0.05, 2.02)
    ax.axis("off")
    lg = fig.add_axes([0.02, 0.035, 0.96, 0.05]); lg.axis("off")
    from matplotlib.patches import Patch
    hs = [Patch(facecolor="#888888", edgecolor="none", label="Started (minutes)"),
          Patch(facecolor=BG_A, edgecolor="#bbbbbb", lw=2, label="Came off the bench (minutes)"),
          Patch(facecolor=CARD_BG, edgecolor=GREY, ls="--", label="Unused substitute"),
          Patch(facecolor="#0a0d12", edgecolor="#1f2733", label="Not in matchday squad")]
    lg.legend(handles=hs, loc="center", ncol=4, fontsize=9, facecolor=CARD_BG, edgecolor=BORDER,
              labelcolor=TEXT, framealpha=.95)
    if note:
        fig.text(0.5, 0.095, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 02 twin polars ───────────────────────────────────────────────────────────
def twin_polars(axes_vals, path, line1, line2, sub, data=None, data_path=None, note=""):
    """axes_vals: [(label, rodri, bernal, fmt)] raw; each axis normalised to the higher of the two."""
    fig = new_fig(14, 8.6)
    top = header(fig, line1, line2, sub=sub)
    n = len(axes_vals)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    ang_c = ang + ang[:1]
    norm = {}
    for lbl, r, b, fmt in axes_vals:
        m = max(r, b) or 1
        norm[lbl] = (r / m * 100, b / m * 100)
    for pi, (name, idx) in enumerate((("Rodri", 0), ("Marc Bernal", 1))):
        ax = fig.add_axes([0.07 + pi * 0.49, 0.13, 0.37, top - 0.25], polar=True)
        ax.set_facecolor(BG_A)
        ax.set_theta_offset(np.pi / 2); ax.set_theta_direction(-1)
        other = 1 - idx
        ov = [norm[a[0]][other] for a in axes_vals] + [norm[axes_vals[0][0]][other]]
        ax.plot(ang_c, ov, ls=(0, (3, 3)), color="#8a97a6", lw=1.2, alpha=.7)
        v = [norm[a[0]][idx] for a in axes_vals]
        v += v[:1]
        ax.plot(ang_c, v, "o-", color=COL[name], lw=2.4, markersize=5)
        ax.fill(ang_c, v, color=COL[name], alpha=.35)
        ax.set_xticks(ang)
        labs = []
        for lbl, r, b, fmt in axes_vals:
            labs.append(f"{lbl}\n{hu(fmt, r if idx == 0 else b)}")
        ax.set_xticklabels(labs, fontsize=8.8, color=TEXT)
        ax.tick_params(axis="x", pad=16)
        ax.set_ylim(0, 100)
        ax.set_yticks([25, 50, 75, 100]); ax.set_yticklabels([])
        ax.grid(color="#ffffff", alpha=.12, ls=(0, (2, 4)))
        ax.spines["polar"].set_color(BORDER)
        fig.text(0.07 + pi * 0.49 + 0.185, top - 0.015, name, ha="center", va="top", fontsize=14,
                 fontweight="bold", color=TXT[name])
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── paired bars (Rodri v Bernal) ─────────────────────────────────────────────
def paired_bars(rows, path, line1, line2, sub, data=None, data_path=None, note="", size=(12, 8.2)):
    """rows: [(label, rodri, bernal, fmt)] ; bars normalised to the higher value in each row."""
    fig = new_fig(*size)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.30, 0.13, 0.64, top - 0.18])
    style_ax(ax, grid_axis=None)
    n = len(rows)
    for i, (lbl, a, b, fmt) in enumerate(rows):
        y = n - i
        m = max(a, b) or 1
        ax.barh(y + .19, a / m * 100, height=.34, color=RODRI)
        ax.barh(y - .19, b / m * 100, height=.34, color=BERNAL)
        ax.text(a / m * 100 + 1.5, y + .19, hu(fmt, a), va="center", fontsize=11, fontweight="bold", color=RODRI_TXT)
        ax.text(b / m * 100 + 1.5, y - .19, hu(fmt, b), va="center", fontsize=11, fontweight="bold", color=BERNAL_TXT)
        ax.text(-2.5, y, lbl, ha="right", va="center", fontsize=10.5, color=TEXT)
    ax.set_xlim(0, 122)
    ax.set_ylim(0.4, n + 1.2)
    ax.set_yticks([]); ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    legend(ax, [("Rodri", RODRI), ("Marc Bernal", BERNAL)], loc="upper right")
    fig.text(0.5, 0.075, "Bar length: share of the higher of the two values in each row", ha="center", fontsize=8.8, color=FAINT)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 08 pizza pair (percentile within a stated Barça set) ─────────────────────
def pizza_pair(metrics, path, line1, line2, sub, data=None, data_path=None, note=""):
    """metrics: [(label, rodri_disp, rodri_pct, bernal_disp, bernal_pct)]"""
    fig = new_fig(15, 9.2)
    top = header(fig, line1, line2, sub=sub)
    n = len(metrics)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    width = 2 * np.pi / n * 0.9
    for pi, name in enumerate(("Rodri", "Marc Bernal")):
        ax = fig.add_axes([0.075 + pi * 0.5, 0.13, 0.35, top - 0.25], polar=True)
        ax.set_facecolor(BG_A)
        ax.set_theta_offset(np.pi / 2); ax.set_theta_direction(-1)
        for a, met in zip(ang, metrics):
            disp, pct = (met[1], met[2]) if pi == 0 else (met[3], met[4])
            ax.bar(a, 100, width=width, bottom=18, color="#1a2434", edgecolor=BG_A, lw=2)
            ax.bar(a, 100, width=width, bottom=18, color="none", edgecolor=COL[name], lw=.6, alpha=.35)
            ax.bar(a, max(pct, 7), width=width, bottom=18, color=COL[name], alpha=.92, edgecolor=BG_A, lw=2)
            ax.text(a, (18 + max(pct, 7) / 2) if pct >= 50 else 66, f"{disp}\n{pct:.0f} pct", ha="center", va="center", fontsize=8.4,
                    fontweight="bold", color=TEXT, bbox=dict(boxstyle="round,pad=0.18", fc=BG_A, ec="none", alpha=.78))
        ax.set_ylim(0, 124)
        ax.set_xticks(ang)
        ax.set_xticklabels([m[0] for m in metrics], fontsize=8.6, fontweight="bold", color=TEXT)
        ax.tick_params(axis="x", pad=10)
        ax.set_yticks([]); ax.grid(False); ax.spines["polar"].set_visible(False)
        fig.text(0.075 + pi * 0.5 + 0.175, top - 0.012, name, ha="center", va="top", fontsize=14,
                 fontweight="bold", color=TXT[name])
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 09 twin heatmaps ─────────────────────────────────────────────────────────
def twin_heatmaps(sets, path, line1, line2, sub, data=None, data_path=None, note=""):
    """sets: [(name, points[{x,y,count}], zone_rows[(label, pct)])]"""
    W, L = fc.W, fc.L
    fig = new_fig(13, 9.4)
    top = header(fig, line1, line2, sub=sub)
    for pi, (name, pts, zrows) in enumerate(sets):
        x0 = 0.03 + pi * 0.5
        ax = fig.add_axes([x0, 0.1, 0.3, top - 0.16])
        ax.set_facecolor(BG_A)
        X = np.array([(100 - q["y"]) * W / 100 for q in pts]); Y = np.array([q["x"] * L / 100 for q in pts])
        wts = np.array([q["count"] for q in pts], dtype=float)
        gx, gy = np.mgrid[0:W:120j, 0:L:186j]
        bw = 5.0
        z = np.zeros_like(gx)
        for xx, yy, ww in zip(X, Y, wts):
            z += ww * np.exp(-((gx - xx) ** 2 + (gy - yy) ** 2) / (2 * bw ** 2))
        z = z / z.max()
        cmap = LinearSegmentedColormap.from_list("t", [BG_A, COL[name], "#fff6e0"])
        ax.contourf(gx, gy, z, levels=14, cmap=cmap, alpha=.95, zorder=1)
        pitch_v(ax, lc="#4a5870", pad=3)
        ax.text(W + 1.5, L / 2, "attack ↑", rotation=90, ha="left", va="center", fontsize=8.5, color=DIM)
        ax.set_xlim(-3, W + 5)
        fig.text(x0 + 0.15, top - 0.012, name, ha="center", va="top", fontsize=14, fontweight="bold", color=TXT[name])
        side = fig.add_axes([x0 + 0.315, 0.2, 0.15, top - 0.32]); side.axis("off")
        y = 0.98
        for lbl, v in zrows:
            if v is None:
                side.text(0, y, lbl, fontsize=10.5, fontweight="bold", color=TEXT, va="top", transform=side.transAxes)
                y -= 0.075 if lbl else 0.035
                continue
            side.text(0, y, lbl, fontsize=9.5, color=DIM, va="top", transform=side.transAxes)
            side.text(1, y, f"{hu('{:.1f}', v)}%", fontsize=11, fontweight="bold", color=TXT[name], va="top", ha="right",
                      transform=side.transAxes)
            y -= 0.075
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 10 form line ─────────────────────────────────────────────────────────────
def form_line(matches, series, avgs, path, line1, line2, sub, data=None, data_path=None, note=""):
    """matches: [label] chronological; series: {name: [(i, rating, started, comp)]};
    avgs: {name: laliga_avg}"""
    fig = new_fig(14, 8.4)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.06, 0.25, 0.92, top - 0.30])
    style_ax(ax, grid_axis="y")
    ax.spines["left"].set_visible(True); ax.spines["left"].set_color(BORDER)
    OFF = {"Rodri": -0.17, "Marc Bernal": 0.17}
    for name, pts in series.items():
        c = COL[name]
        # break the line wherever the player did not play in the intervening match
        seg_x, seg_y = [], []
        prev = None
        for i, r, started, comp in pts:
            if prev is not None and i != prev + 1:
                ax.plot(seg_x, seg_y, color=c, lw=1.6, alpha=.75, zorder=3)
                seg_x, seg_y = [], []
            seg_x.append(i + OFF[name]); seg_y.append(r); prev = i
        ax.plot(seg_x, seg_y, color=c, lw=1.6, alpha=.75, zorder=3)
        for i, r, started, comp in pts:
            mk = "o" if comp == "LaLiga" else "D"
            ax.scatter([i + OFF[name]], [r], s=70 if mk == "o" else 55, marker=mk, color=c if started else BG_A,
                       edgecolor=c, lw=2, zorder=6 if name == "Rodri" else 5)
        ax.axhline(avgs[name], color=c, lw=1, ls=(0, (4, 4)), alpha=.8, zorder=2)
        ax.text(len(matches) - 0.3, avgs[name] + 0.06, f"LaLiga avg {hu('{:.2f}', avgs[name])}", ha="left", va="bottom",
                fontsize=9, color=TXT[name], fontweight="bold", zorder=7,
                bbox=dict(boxstyle="round,pad=0.2", fc=BG_A, ec="none"))
    ax.set_xticks(range(len(matches)))
    ax.set_xticklabels(matches, rotation=90, ha="center", fontsize=8.4, color=DIM)
    ax.set_xlim(-0.6, len(matches) + 1.9)
    ax.set_ylim(6.0, 9.3)
    ax.set_ylabel("Match rating", fontsize=10, color=DIM)
    from matplotlib.lines import Line2D
    hs = [Line2D([0], [0], color=RODRI, lw=2, label="Rodri"), Line2D([0], [0], color=BERNAL, lw=2, label="Marc Bernal"),
          Line2D([0], [0], marker="o", ls="", markerfacecolor="#bbbbbb", markeredgecolor="#bbbbbb", label="Started"),
          Line2D([0], [0], marker="o", ls="", markerfacecolor=BG_A, markeredgecolor="#bbbbbb", markeredgewidth=2, label="Off the bench"),
          Line2D([0], [0], marker="D", ls="", markerfacecolor="#bbbbbb", markeredgecolor="#bbbbbb", label="Champions League")]
    ax.legend(handles=hs, loc="upper left", ncol=5, fontsize=8.8, facecolor=CARD_BG, edgecolor=BORDER,
              labelcolor=TEXT, framealpha=.95)
    if note:
        fig.text(0.5, 0.04, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 11 swaps vs overlaps ─────────────────────────────────────────────────────
def overlap_bars(rows, path, line1, line2, sub, data=None, data_path=None, note=""):
    """rows: [(label, rodri_alone, together, bernal_alone, confirmed_bool, starter)] ; starter's minutes drawn first"""
    fig = new_fig(12.5, 9.6)
    top = header(fig, line1, line2, sub=sub)
    ax = fig.add_axes([0.25, 0.2, 0.70, top - 0.26])
    style_ax(ax, grid_axis="x")
    n = len(rows)
    for i, (lbl, ra, tg, ba, conf, starter) in enumerate(rows):
        y = n - i
        if starter == "Rodri":
            segs = [(ra, RODRI), (tg, "#f2f2f2"), (ba, BERNAL)]
        else:
            segs = [(ba, BERNAL), (tg, "#f2f2f2"), (ra, RODRI)]
        left = 0
        for w, c in segs:
            if w:
                ax.barh(y, w, left=left, height=.62, color=c)
                if c == "#f2f2f2":
                    ax.text(left + w / 2, y, str(w), ha="center", va="center", fontsize=9.5, fontweight="bold", color="#111111")
            left += w
        ax.text(-2, y, lbl + (" *" if conf else ""), ha="right", va="center", fontsize=10, color=TEXT)
    ax.set_xlim(0, 95)
    ax.set_ylim(0.4, n + 0.6)
    ax.set_yticks([])
    ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax.set_xlabel("Minutes, in match order: the starter's minutes first", fontsize=9.5, color=DIM)
    lg = fig.add_axes([0.05, 0.085, 0.9, 0.04]); lg.axis("off")
    legend(lg, [("Rodri without Bernal", RODRI), ("Both on the pitch (estimate)", "#f2f2f2"),
                ("Bernal without Rodri", BERNAL)], loc="center", fontsize=9, ncol=3)
    if note:
        fig.text(0.5, 0.045, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)


# ── 12 year on year (two panels) ─────────────────────────────────────────────
def yoy_panels(panels, path, line1, line2, sub, data=None, data_path=None, note=""):
    """panels: [(name, title, old_label, new_label, rows[(metric, old, new, fmt)])]"""
    fig = new_fig(14, 8.4)
    top = header(fig, line1, line2, sub=sub)
    for pi, (name, title, ol, nl, rows) in enumerate(panels):
        ax = fig.add_axes([0.19 + pi * 0.5, 0.15, 0.27, top - 0.24])
        style_ax(ax, grid_axis=None)
        ax.spines["bottom"].set_visible(False)
        n = len(rows)
        for i, (m, o, nw, fmt) in enumerate(rows):
            y = n - i
            mx = max(o, nw) or 1
            xo, xn = o / mx * 100, nw / mx * 100
            yo = y + (0.2 if abs(xo - xn) < 5 else 0)
            ax.plot([xo, xn], [yo, y], color="#4a5870", lw=2.2, zorder=2)
            ax.scatter([xo], [yo], s=60, color=GREY, zorder=3)
            ax.scatter([xn], [y], s=85, color=COL[name], zorder=4, edgecolor="white", lw=.8)
            lo_is_old = xo <= xn
            ax.text((xo if lo_is_old else xn) - 4, y, hu(fmt, o if lo_is_old else nw), ha="right", va="center",
                    fontsize=9.5, color=DIM if lo_is_old else TXT[name], fontweight="bold")
            ax.text((xn if lo_is_old else xo) + 4, y, hu(fmt, nw if lo_is_old else o), ha="left", va="center",
                    fontsize=9.5, color=TXT[name] if lo_is_old else DIM, fontweight="bold")
            ax.text(-0.02, y, m, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9.5, color=TEXT)
        ax.set_xlim(-5, 125)
        ax.set_ylim(0.4, n + 0.8)
        ax.set_yticks([]); ax.set_xticks([])
        fig.text(0.19 + pi * 0.5 + 0.05, top - 0.012, title, ha="center", va="top", fontsize=12.5, fontweight="bold",
                 color=TXT[name])
        fig.text(0.19 + pi * 0.5 + 0.05, top - 0.045, f"grey: {ol}   ·   colour: {nl}", ha="center", va="top",
                 fontsize=9, color=DIM)
    if note:
        fig.text(0.5, 0.05, note, ha="center", fontsize=8.8, color=DIM)
    footer(fig)
    return save(fig, path, data, data_path)
