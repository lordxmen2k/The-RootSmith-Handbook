#!/usr/bin/env python3
"""
Cover plates for "The RootSmith Handbook".

Style: blueprint / technical drawing. Drawn at random from the fixed
fourteen-item house pool (seed 435085905865830457); the record of the draw
is in research/cover_draw.json.

The plate is the drawing sheet: a blueprint ground with a construction
grid, a sequence diagram of the RSCP/1 handshake, the trust anchor and
its leaves, dimension lines and a title block. The typography is set in
LaTeX over it, so the lettering is the book's own face.

Output: 300 DPI JPEG at 6 x 9 inches.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

GROUND = "#0A2540"      # blueprint ground
GRID_MINOR = "#12314F"
GRID_MAJOR = "#1B4570"
LINE = "#8FD6C0"        # the drawing ink, in the book's accent
LINE_DIM = "#4C7D70"
PAPER = "#DDE7F0"       # annotation paper
ACCENT2 = "#E0A458"     # the second rule, for emphasis

W_IN, H_IN = 6.0, 9.0
DPI = 300


def sheet():
    """A 6 x 9 inch blueprint sheet with a construction grid."""
    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI)
    fig.patch.set_facecolor(GROUND)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_IN)
    ax.set_ylim(0, H_IN)
    ax.axis("off")
    # The construction grid, in inches. Written as for-loops over computed
    # positions: a while-loop here once lost its increment line and spun
    # silently, drawing millions of lines.
    for i in range(1, int(round(W_IN * 4)) + 1):
        x = i * 0.25
        major = (i % 4 == 0)
        ax.plot([x, x], [0, H_IN], color=GRID_MAJOR if major else GRID_MINOR,
                linewidth=0.9 if major else 0.55, zorder=1)
    for j in range(1, int(round(H_IN * 4)) + 1):
        y = j * 0.25
        major = (j % 4 == 0)
        ax.plot([0, W_IN], [y, y], color=GRID_MAJOR if major else GRID_MINOR,
                linewidth=0.9 if major else 0.55, zorder=1)
    return fig, ax


def cropmarks(ax, inset=0.16, length=0.22):
    for x, sx in ((inset, 1), (W_IN - inset, -1)):
        for y, sy in ((inset, 1), (H_IN - inset, -1)):
            ax.plot([x, x + sx * length], [y, y], color=LINE_DIM, lw=0.8,
                    zorder=6)
            ax.plot([x, x], [y, y + sy * length], color=LINE_DIM, lw=0.8,
                    zorder=6)


def dimline(ax, x1, y1, x2, y2, text, offset=0.10, side="above"):
    """A dimension line with ticks at both ends and a label."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<|-|>", color=ACCENT2, lw=0.9,
                                mutation_scale=7, shrinkA=0, shrinkB=0),
                zorder=6)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if side == "above":
        ax.text(mx, my + offset, text, color=PAPER, fontsize=5.4,
                ha="center", va="bottom", family="DejaVu Sans Mono",
                zorder=7)
    else:
        ax.text(mx, my - offset, text, color=PAPER, fontsize=5.4,
                ha="center", va="top", family="DejaVu Sans Mono", zorder=7)


def note(ax, x, y, text, size=5.4, color=PAPER, ha="left", va="center",
         weight="normal"):
    ax.text(x, y, text, color=color, fontsize=size, ha=ha, va=va,
            family="DejaVu Sans Mono", zorder=7, fontweight=weight)


def lifelines(ax, xa, xb, y0, y1):
    for x in (xa, xb):
        ax.plot([x, x], [y0, y1], color=LINE_DIM, lw=0.9, zorder=3)


def message(ax, x1, x2, y, label, colour=LINE):
    ax.add_patch(FancyArrowPatch((x1, y), (x2, y), arrowstyle="-|>",
                                 mutation_scale=9, color=colour, lw=1.15,
                                 zorder=5))
    ax.text((x1 + x2) / 2, y + 0.13, label, color=colour, fontsize=5.6,
            ha="center", va="bottom", family="DejaVu Sans Mono", zorder=7)


# ---------------------------------------------------------------------------
def front():
    fig, ax = sheet()

    # ---- the handshake, as a sequence diagram --------------------------
    xa, xb = 1.05, 4.95
    top, bot = 6.95, 4.15
    lifelines(ax, xa, xb, bot, top)
    ax.add_patch(Rectangle((xa - 0.50, top), 1.00, 0.34, facecolor="none",
                           edgecolor=LINE_DIM, lw=0.8, zorder=4))
    ax.add_patch(Rectangle((xb - 0.50, top), 1.00, 0.34, facecolor="none",
                           edgecolor=LINE_DIM, lw=0.8, zorder=4))
    note(ax, xa, top + 0.17, "CLIENT", color=LINE, ha="center", size=6.2,
         weight="bold")
    note(ax, xb, top + 0.17, "SERVER", color=LINE, ha="center", size=6.2,
         weight="bold")

    ys = [6.36, 5.87, 5.38, 4.89]
    message(ax, xa, xb, ys[0], "client_hello      kem_pub, x25519_pub, nonce, cert")
    message(ax, xb, xa, ys[1], "server_hello      kem_ct, x25519_pub, cert")
    message(ax, xb, xa, ys[2], "server_verify     signature over the transcript")
    message(ax, xa, xb, ys[3], "client_verify     signature over the transcript")

    dimline(ax, xa, ys[3] - 0.40, xb, ys[3] - 0.40,
            "64 BYTES   ML-KEM | X25519   ->   HKDF   ->   c2s | s2c", 0.12)
    dimline(ax, xa, ys[0] + 0.30, xb, ys[0] + 0.30,
            "MUTUAL AUTHENTICATION   EVERY KEY PAIR EPHEMERAL", 0.12)

    # ---- the sealed envelope, lower right -------------------------------
    ex, ey = 4.25, 3.10
    ax.add_patch(Rectangle((ex - 1.05, ey - 0.60), 2.10, 1.20, facecolor="none",
                           edgecolor=LINE, lw=1.0, zorder=4))
    for i, (lab, col) in enumerate((("KEM CIPHERTEXT", LINE),
                                    ("WRAPPED DATA KEY", ACCENT2),
                                    ("PAYLOAD CIPHERTEXT", LINE))):
        yy = ey + 0.34 - i * 0.34
        ax.add_patch(Rectangle((ex - 0.92, yy - 0.10), 1.84, 0.20,
                               facecolor="none", edgecolor=col, lw=0.8,
                               zorder=5))
        note(ax, ex, yy, lab, color=PAPER, ha="center", size=5.0)
    note(ax, ex, ey - 0.80, "SEALED ENVELOPE", color=LINE, ha="center",
         size=6.0, weight="bold")
    dimline(ax, ex - 1.05, ey + 0.72, ex + 1.05, ey + 0.72,
            "THREE KEYS", 0.10)

    # ---- notes column, lower left ---------------------------------------
    notes = [
        "1.  ANCHOR FORGED BY THE OPERATOR.",
        "2.  AGREEMENT KEYS EPHEMERAL PER HANDSHAKE.",
        "3.  SIGNATURE COMPOSITE: ML-DSA + Ed25519.",
        "4.  ROOT SIGNED WITH SLH-DSA.",
        "5.  NO CA. NO ROOT STORE. NO LEDGER.",
    ]
    for i, t in enumerate(notes):
        note(ax, 0.62, 3.62 - i * 0.26, t, color=PAPER, size=5.6)

    # ---- drawing title block, lower right corner ------------------------
    bx, by, bw, bh = 3.02, 0.42, 2.62, 1.12
    ax.add_patch(Rectangle((bx, by), bw, bh, facecolor="none", edgecolor=LINE,
                           lw=1.0, zorder=6))
    for i in range(1, 3):
        ax.plot([bx, bx + bw], [by + bh * i / 3, by + bh * i / 3],
                color=LINE_DIM, lw=0.7, zorder=6)
    ax.plot([bx + bw * 0.44, bx + bw * 0.44], [by, by + bh],
            color=LINE_DIM, lw=0.7, zorder=6)
    note(ax, bx + 0.06, by + bh * 0.83, "DRAWING", color=LINE_DIM, size=4.6)
    note(ax, bx + 0.06, by + bh * 0.50, "TITLE", color=LINE_DIM, size=4.6)
    note(ax, bx + 0.06, by + bh * 0.17, "SCALE", color=LINE_DIM, size=4.6)
    note(ax, bx + bw * 0.44 + 0.06, by + bh * 0.83, "RSCP/1  ---  TRUST DOMAIN",
         color=PAPER, size=4.8)
    note(ax, bx + bw * 0.44 + 0.06, by + bh * 0.50, "ROOTSMITH", color=PAPER,
         size=4.8)
    note(ax, bx + bw * 0.44 + 0.06, by + bh * 0.17, "NTS", color=PAPER, size=4.8)

    cropmarks(ax)
    fig.savefig(FIG / "cover_front_art.png", dpi=DPI, facecolor=GROUND)
    plt.close(fig)
    print("wrote cover_front_art.png")


# ---------------------------------------------------------------------------
def back():
    fig, ax = sheet()

    # a large, quiet schematic: the anchor and its leaves, low on the page
    cx, cy, r = 3.0, 2.72, 0.72
    for rr, lw in ((r, 1.2), (r - 0.12, 0.6), (r - 0.30, 0.6)):
        ax.add_patch(Circle((cx, cy), rr, facecolor="none", edgecolor=LINE,
                            lw=lw, zorder=4))
    for k in range(60):
        a = k * math.pi / 30
        r0 = r + 0.04
        r1 = r + (0.16 if k % 5 == 0 else 0.09)
        ax.plot([cx + r0 * math.cos(a), cx + r1 * math.cos(a)],
                [cy + r0 * math.sin(a), cy + r1 * math.sin(a)],
                color=LINE_DIM, lw=0.6, zorder=4)
    ax.plot([cx - 0.34, cx + 0.34], [cy, cy], color=LINE, lw=1.2, zorder=5)
    ax.plot([cx, cx], [cy - 0.34, cy + 0.34], color=LINE, lw=1.2, zorder=5)
    note(ax, cx, cy - 0.56, "THE ANCHOR", color=ACCENT2, ha="center", size=6.4,
         weight="bold")

    for dx, dy in ((-2.00, 0.60), (2.00, 0.60), (-1.70, -1.12), (1.70, -1.12)):
        lx, ly = cx + dx, cy + dy
        ax.plot([cx, lx], [cy - r - 0.02, ly + 0.20], color=LINE_DIM, lw=0.8,
                zorder=3)
        ax.add_patch(Rectangle((lx - 0.34, ly - 0.22), 0.68, 0.44,
                               facecolor="none", edgecolor=LINE, lw=0.9,
                               zorder=4))
        ax.add_patch(Rectangle((lx - 0.34, ly - 0.22), 0.68, 0.09,
                               facecolor=LINE, edgecolor="none", alpha=0.55,
                               zorder=4))

    note(ax, cx, 1.18,
         "ONE TRUST DOMAIN   ONE ROOT   EVERY LEAF ACCOUNTED FOR",
         color=PAPER, size=5.6, ha="center")

    # a quiet rule across the top, where the blurb will sit
    ax.plot([0.90, 5.10], [8.15, 8.15], color=LINE, lw=1.4, zorder=5)
    ax.plot([0.90, 5.10], [8.07, 8.07], color=ACCENT2, lw=0.8, zorder=5)

    cropmarks(ax)
    fig.savefig(FIG / "cover_back_art.png", dpi=DPI, facecolor=GROUND)
    plt.close(fig)
    print("wrote cover_back_art.png")


if __name__ == "__main__":
    front()
    back()
