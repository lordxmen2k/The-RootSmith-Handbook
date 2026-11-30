#!/usr/bin/env python3
"""
Figures for "The RootSmith Handbook".

Sixteen figures. Every number in them is taken from a document the book
cites, and every diagram describes a structure the book specifies in the
text, so that a reader can check the picture against the prose.

Output: vector PDF into ../figures/ at the book's text width.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BG = "#0C1016"
PANEL = "#151D27"
EDGE = "#27333F"
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
AMBER = "#E0A458"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "axes.edgecolor": EDGE,
    "grid.color": EDGE,
    "font.family": "DejaVu Sans",
    "font.size": 7.4,
    "axes.titlesize": 8.4,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
    "legend.frameon": False,
})

W = 4.6   # the text measure of a 6 x 9 book with the house margins


def save(fig, name):
    # No tight bounding box. When the tight box grows beyond the figure,
    # matplotlib paints the excess white, and a white hairline appears at
    # the edge of the plate. The figure is saved at its own size, with
    # the dark ground carried all the way to the edge.
    p = FIG / (name + ".pdf")
    fig.savefig(p)
    plt.close(fig)
    print("wrote", p.name)


def ground(fig):
    """Paint the page edge to edge.

    The PDF backend rounds the page height, and the figure's own
    background patch does not quite reach the rounded edge, which leaves
    a white hairline along the bottom of every plate. A rectangle in
    figure coordinates, drawn slightly oversized, closes it.
    """
    fig.add_artist(Rectangle((-0.05, -0.05), 1.10, 1.10,
                             transform=fig.transFigure, facecolor=BG,
                             edgecolor="none", zorder=-10))


def canvas(w=W, h=2.4):
    fig, ax = plt.subplots(figsize=(w, h))
    ground(fig)
    ax.set_position([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return fig, "canvas" == "canvas" and ax


def box(ax, x, y, w, h, text, fc=PANEL, ec=EDGE, tc=TXT, size=7.0,
        weight="normal", lw=0.8, ls="-"):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec,
                           linewidth=lw, linestyle=ls, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=tc, fontsize=size, zorder=3, wrap=True,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2, color=ACCENT, lw=1.0, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=8, color=color,
                                 linewidth=lw, linestyle=ls, zorder=4,
                                 connectionstyle="arc3,rad=%f" % rad,
                                 shrinkA=1, shrinkB=1))


def label(ax, x, y, text, color=TXTDIM, size=6.6, ha="center", va="center",
          weight="normal", style="normal"):
    ax.text(x, y, text, ha=ha, va=va, color=color, fontsize=size,
            zorder=5, fontweight=weight, fontstyle=style)


# ---------------------------------------------------------------------------
def fig_permissions():
    fig, ax = canvas(W, 2.95)
    rows = [
        ("Who may say a\ncertificate is valid",
         "a commercial CA,\nthrough a browser root store",
         "you forge the root;\nonly your software trusts it"),
        ("Who may say a\nname resolves",
         "a DNS operator,\nand the registrar",
         "out of scope --- RootSmith\nauthenticates peers, not names"),
        ("Who may say a\nmachine is trustworthy",
         "a cloud attestation\nservice",
         "not answered; a compromised\nhost defeats the design"),
    ]
    label(ax, 0.25, 0.965, "ORDINARY DEPLOYMENT", color=TXTDIM, size=6.4,
          weight="bold")
    label(ax, 0.73, 0.965, "ROOTSMITH", color=ACCENT, size=6.4, weight="bold")
    for i, (q, left, right) in enumerate(rows):
        y = 0.78 - i * 0.27
        box(ax, 0.03, y - 0.10, 0.20, 0.20, q, fc=BG, ec=ACCENTDIM, tc=TXT,
            size=6.4)
        box(ax, 0.27, y - 0.10, 0.32, 0.20, left, fc=PANEL, ec=EDGE,
            tc=TXTDIM, size=6.4)
        box(ax, 0.63, y - 0.10, 0.34, 0.20, right, fc=PANEL, ec=ACCENT,
            tc=TXT, size=6.4)
    label(ax, 0.50, 0.035,
          "Each row names a party whose permission the deployment relies on.",
          color=TXTDIM, size=6.2)
    save(fig, "fig_permissions")


# ---------------------------------------------------------------------------
def fig_quantum_cost():
    fig, ax = plt.subplots(figsize=(W, 2.25))
    ground(fig)
    names = ["AES-128", "AES-256", "ECDH P-256", "RSA-2048"]
    classical = [128, 256, 128, 112]
    quantum = [64, 128, 0, 0]
    y = range(len(names))
    ax.barh([v + 0.19 for v in y], classical, height=0.34, color=ACCENTDIM,
            label="classical")
    ax.barh([v - 0.19 for v in y], quantum, height=0.34, color=AMBER,
            label="quantum")
    for i, (c, q) in enumerate(zip(classical, quantum)):
        ax.text(c + 5, i + 0.19, "%d bits" % c, va="center", color=TXT,
                fontsize=6.6)
        if q:
            ax.text(q + 5, i - 0.19, "%d bits" % q, va="center", color=TXT,
                    fontsize=6.6)
        else:
            ax.text(5, i - 0.19, "no longer secure", va="center", color=AMBER,
                    fontsize=6.6)
    fig.subplots_adjust(left=0.20, right=0.955, top=0.94, bottom=0.20)
    ax.set_yticks(list(y))
    ax.set_yticklabels(names)
    ax.set_xlim(0, 300)
    ax.set_xlabel("effective security")
    ax.legend(loc="lower right", fontsize=6.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linewidth=0.5, alpha=0.55, axis="x")
    ax.set_axisbelow(True)
    save(fig, "fig_quantum_cost")


# ---------------------------------------------------------------------------
def fig_migration():
    fig, ax = canvas(W, 1.75)
    ax.plot([0.05, 0.95], [0.50, 0.50], color=EDGE, linewidth=1.2)
    marks = [
        (0.07, "13 Aug\n2024", "FIPS 203, 204,\n205 published", ACCENT),
        (0.33, "27 Oct\n2026", "NIST IR 8547:\nthe transition schedule", ACCENT),
        (0.58, "31 Dec\n2030", "key establishment;\nclassical deprecated", AMBER),
        (0.78, "31 Dec\n2031", "signatures, most\nsensitive systems", AMBER),
        (0.94, "2035", "classical\ndisallowed", AMBER),
    ]
    for x, when, what, col in marks:
        ax.plot([x], [0.50], marker="o", markersize=4.2, color=col, zorder=3)
        ax.plot([x, x], [0.50, 0.62], color=col, linewidth=0.7, zorder=2)
        label(ax, x, 0.70, when, color=col, size=6.6, weight="bold")
        label(ax, x, 0.28, what, color=TXTDIM, size=6.2)
    label(ax, 0.50, 0.07,
          "Dates after 2030 bind NIST standards; the schedule reaches private "
          "deployments through procurement.", color=TXTDIM, size=6.2)
    save(fig, "fig_migration")


# ---------------------------------------------------------------------------
def fig_lattice():
    fig, ax = canvas(W, 2.35)
    # left: LWE
    label(ax, 0.245, 0.93, "KEY ENCAPSULATION --- ML-KEM", color=ACCENT,
          size=6.8, weight="bold")
    box(ax, 0.03, 0.62, 0.42, 0.20, "$b = As + e\ \ (\mathrm{mod}\ q)$", fc=PANEL,
        ec=ACCENT, tc=TXT, size=8.0)
    box(ax, 0.03, 0.34, 0.20, 0.16, "$A$  public\nrandom", fc=BG, ec=EDGE,
        tc=TXTDIM, size=6.6)
    box(ax, 0.25, 0.34, 0.20, 0.16, "$s$  the secret", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.6)
    box(ax, 0.03, 0.08, 0.42, 0.16,
        "$e$  small noise: the reason\nrecovering $s$ is hard", fc=BG,
        ec=AMBER, tc=TXTDIM, size=6.6)
    arrow(ax, 0.135, 0.34, 0.135, 0.50, color=ACCENTDIM)
    arrow(ax, 0.35, 0.34, 0.32, 0.50, color=ACCENTDIM)
    arrow(ax, 0.24, 0.24, 0.24, 0.34, color=AMBER)
    # right: SIS
    label(ax, 0.755, 0.93, "SIGNATURE --- ML-DSA", color=ACCENT, size=6.8,
          weight="bold")
    box(ax, 0.56, 0.62, 0.41, 0.20, "find a short $z$ with\n$Az = 0\ \ (\mathrm{mod}\ q)$",
        fc=PANEL, ec=ACCENT, tc=TXT, size=7.6)
    box(ax, 0.56, 0.34, 0.41, 0.16, "$A$  public matrix", fc=BG, ec=EDGE,
        tc=TXTDIM, size=6.6)
    box(ax, 0.56, 0.08, 0.41, 0.16,
        "the signer knows $z$; the verifier\nonly checks the equation", fc=BG,
        ec=AMBER, tc=TXTDIM, size=6.6)
    arrow(ax, 0.765, 0.50, 0.765, 0.62, color=ACCENTDIM)
    arrow(ax, 0.765, 0.24, 0.765, 0.34, color=AMBER)
    label(ax, 0.50, 0.01, "One hardness assumption, two uses.", color=TXTDIM,
          size=6.2)
    save(fig, "fig_lattice")


# ---------------------------------------------------------------------------
def fig_slh_tree():
    fig, ax = canvas(W, 2.65)
    box(ax, 0.40, 0.80, 0.20, 0.13, "hypertree\nroot", fc=PANEL, ec=ACCENT,
        tc=TXT, size=6.6)
    for x in (0.22, 0.58):
        box(ax, x, 0.55, 0.20, 0.13, "XMSS\nnode", fc=PANEL, ec=EDGE,
            tc=TXTDIM, size=6.6)
        arrow(ax, 0.50, 0.80, x + 0.10, 0.68, color=ACCENTDIM)
    for x in (0.10, 0.34, 0.46, 0.70):
        box(ax, x, 0.30, 0.16, 0.13, "WOTS+\nleaf", fc=BG, ec=EDGE,
            tc=TXTDIM, size=6.4)
    arrow(ax, 0.32, 0.55, 0.18, 0.43, color=ACCENTDIM)
    arrow(ax, 0.32, 0.55, 0.42, 0.43, color=ACCENTDIM)
    arrow(ax, 0.68, 0.55, 0.54, 0.43, color=ACCENTDIM)
    arrow(ax, 0.68, 0.55, 0.78, 0.43, color=ACCENTDIM)
    for i in range(3):
        box(ax, 0.10 + i * 0.22, 0.08, 0.16, 0.11, "FORS\ntree", fc=BG,
            ec=AMBER, tc=TXTDIM, size=6.2)
    label(ax, 0.50, 0.045,
          "The message digest chooses a leaf in each FORS tree;\n"
          "the authentication path is what the signature carries.",
          color=TXTDIM, size=6.2)
    save(fig, "fig_slh_tree")


# ---------------------------------------------------------------------------
def fig_hybrid():
    fig, ax = canvas(W, 2.05)
    box(ax, 0.05, 0.58, 0.33, 0.22,
        "ML-KEM-768\nencapsulation\n32-byte secret", fc=PANEL, ec=ACCENT,
        tc=TXT, size=7.0)
    box(ax, 0.05, 0.22, 0.33, 0.22,
        "X25519\nexchange\n32-byte secret", fc=PANEL, ec=ACCENT, tc=TXT,
        size=7.0)
    box(ax, 0.47, 0.40, 0.20, 0.22, "concat\n64 bytes", fc=BG, ec=AMBER,
        tc=TXT, size=7.2, weight="bold")
    arrow(ax, 0.38, 0.69, 0.47, 0.53, color=ACCENTDIM)
    arrow(ax, 0.38, 0.33, 0.47, 0.49, color=ACCENTDIM)
    box(ax, 0.74, 0.40, 0.22, 0.22, "HKDF-SHA256\nsalt: transcript", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.8)
    arrow(ax, 0.67, 0.51, 0.74, 0.51, color=AMBER)
    label(ax, 0.50, 0.10,
          "Both secrets are required: breaking either one yields nothing.",
          color=TXTDIM, size=6.4)
    save(fig, "fig_hybrid")


# ---------------------------------------------------------------------------
def fig_kem():
    fig, ax = canvas(W, 2.45)
    box(ax, 0.03, 0.70, 0.30, 0.16, "client_hello\nkem_pub, x25519_pub", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.4)
    box(ax, 0.03, 0.44, 0.30, 0.16, "server_hello\nkem_ct, x25519_pub", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.4)
    box(ax, 0.03, 0.18, 0.30, 0.16, "server_verify\nthen client_verify", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.4)
    arrow(ax, 0.33, 0.78, 0.47, 0.78, color=ACCENTDIM)
    arrow(ax, 0.33, 0.52, 0.47, 0.52, color=ACCENTDIM)
    arrow(ax, 0.33, 0.26, 0.47, 0.26, color=ACCENTDIM)
    box(ax, 0.47, 0.62, 0.26, 0.22, "shared secret\nML-KEM | X25519", fc=PANEL,
        ec=ACCENT, tc=TXT, size=7.0)
    box(ax, 0.47, 0.32, 0.26, 0.22, "transcript hash\n(public salt)", fc=PANEL,
        ec=EDGE, tc=TXTDIM, size=6.8)
    box(ax, 0.78, 0.47, 0.20, 0.22, "c2s key\ns2c key", fc=BG, ec=AMBER,
        tc=TXT, size=7.0, weight="bold")
    arrow(ax, 0.60, 0.62, 0.60, 0.54, color=ACCENTDIM)
    arrow(ax, 0.73, 0.73, 0.78, 0.66, color=ACCENTDIM)
    arrow(ax, 0.73, 0.43, 0.78, 0.50, color=ACCENTDIM)
    label(ax, 0.50, 0.06,
          "The transcript is public and is only a salt; the ephemeral shared "
          "secret is the secret.", color=TXTDIM, size=6.3)
    save(fig, "fig_kem")


# ---------------------------------------------------------------------------
def fig_cert():
    fig, ax = canvas(W, 2.75)
    lines = [
        ('"version": "rootsmith-cert/1"', ACCENTDIM),
        ('"subject": { "common_name": "clinic-api" }', TXT),
        ('"issuer": { "common_name": "Clinic Root" }', TXT),
        ('"public_keys": { "ML-DSA-65": "...", "Ed25519": "..." }', AMBER),
        ('"signatures": { "ML-DSA-65": "...", "Ed25519": "..." }', AMBER),
        ('"signer_algorithms": [ "ML-DSA-65", "Ed25519" ]', ACCENT),
        ('"not_before": "...", "not_after": "..."', TXTDIM),
    ]
    y = 0.80
    for text, col in lines:
        box(ax, 0.04, y - 0.055, 0.56, 0.075, text, fc=PANEL, ec=EDGE, tc=col,
            size=6.2, lw=0.5)
        y -= 0.105
    notes = [
        (0.795, "the subject's own keys:\nothers verify its signatures"),
        (0.570, "the issuer's signatures:\nmade over the document\n"
                "with 'signatures' removed"),
        (0.315, "which algorithms the issuer\nactually signed with"),
    ]
    for yy, text in notes:
        label(ax, 0.635, yy, text, color=TXTDIM, size=6.0, ha="left")
    arrow(ax, 0.61, 0.795, 0.63, 0.795, color=ACCENTDIM, lw=0.7)
    arrow(ax, 0.61, 0.485, 0.63, 0.60, color=ACCENTDIM, lw=0.7)
    arrow(ax, 0.61, 0.380, 0.63, 0.34, color=ACCENTDIM, lw=0.7)
    label(ax, 0.50, 0.055,
          "Two sets of keys: the subject's check the subject's signatures,\n"
          "the issuer's check the issuer's.", color=TXTDIM, size=6.1)
    save(fig, "fig_cert")


# ---------------------------------------------------------------------------
def fig_intent():
    fig, ax = canvas(W, 2.35)
    box(ax, 0.05, 0.56, 0.40, 0.30,
        "intent record\n\naction, resource,\nparameters", fc=PANEL, ec=EDGE,
        tc=TXT, size=6.8)
    box(ax, 0.55, 0.56, 0.40, 0.30,
        "binds\n\nrequest_digest\ncontext_digests\ntranscript_digest", fc=BG,
        ec=ACCENT, tc=TXT, size=6.8)
    arrow(ax, 0.45, 0.71, 0.55, 0.71, color=ACCENT)
    box(ax, 0.20, 0.12, 0.60, 0.22,
        "signature over the canonical form\nML-DSA-65 + Ed25519", fc=BG,
        ec=AMBER, tc=TXT, size=6.8, weight="bold")
    arrow(ax, 0.25, 0.56, 0.38, 0.34, color=AMBER)
    arrow(ax, 0.75, 0.56, 0.62, 0.34, color=AMBER)
    label(ax, 0.50, 0.055,
          "The agent may propose anything. It cannot sign,\n"
          "and the signature covers the bytes about to go on the wire.",
          color=TXTDIM, size=6.2)
    save(fig, "fig_intent")


# ---------------------------------------------------------------------------
def fig_monitor():
    fig, ax = canvas(W, 3.5)
    box(ax, 0.30, 0.88, 0.40, 0.10, "request bytes", fc=BG, ec=EDGE, tc=TXT,
        size=7.0, weight="bold")
    label(ax, 0.50, 0.845,
          "every check is arithmetic over bytes the model did not write",
          color=TXTDIM, size=6.3)
    steps = [
        ("derive the tool from the\nrequest's own method and path",
         "GET  ->  http:GET", ACCENT),
        ("compare it with the action\nthe signed intent claimed", "",
         ACCENT),
        ("compare the claimed context\ndigests with what the runtime saw",
         "", ACCENT),
        ("check the intent's digests\nagainst the untrusted set", "",
         AMBER),
        ("check the grant covers it,\nand that the policy may only shrink",
         "", AMBER),
    ]
    y = 0.77
    for text, right, col in steps:
        box(ax, 0.22, y - 0.10, 0.44, 0.115, text, fc=PANEL, ec=col, tc=TXT,
            size=6.4)
        if right:
            label(ax, 0.72, y - 0.04, right, color=TXTDIM, size=6.2, ha="left")
        y -= 0.135
    arrow(ax, 0.50, 0.88, 0.50, 0.775, color=ACCENTDIM, lw=0.8)
    for i in range(4):
        arrow(ax, 0.50, 0.77 - i * 0.135 - 0.10,
              0.50, 0.77 - (i + 1) * 0.135 + 0.015, color=ACCENTDIM, lw=0.8)
    box(ax, 0.06, 0.02, 0.36, 0.09, "DENY", fc=BG, ec=AMBER, tc=AMBER, size=7.4,
        weight="bold")
    box(ax, 0.58, 0.02, 0.36, 0.09, "ALLOW", fc=BG, ec=ACCENT, tc=ACCENT,
        size=7.4, weight="bold")
    save(fig, "fig_monitor")


# ---------------------------------------------------------------------------
def fig_keystore():
    fig, ax = canvas(W, 2.15)
    box(ax, 0.04, 0.42, 0.24, 0.34,
        "the agent\n\nno key\nno import path\nto the keystore", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.6)
    box(ax, 0.38, 0.42, 0.24, 0.34,
        "the signer\n\nholds the key\nsigns intents\nand certificates", fc=PANEL,
        ec=ACCENT, tc=TXT, size=6.6)
    box(ax, 0.72, 0.42, 0.24, 0.34,
        "the boundary\n\nfile backend today;\nHSM or PKCS#11\nbehind KeyCustody",
        fc=BG, ec=AMBER, tc=TXT, size=6.6)
    arrow(ax, 0.28, 0.59, 0.38, 0.59, color=ACCENTDIM)
    arrow(ax, 0.62, 0.59, 0.72, 0.59, color=ACCENTDIM)
    label(ax, 0.50, 0.20, "proposes", color=TXTDIM, size=6.4)
    label(ax, 0.50, 0.09, "signs", color=TXTDIM, size=6.4)
    label(ax, 0.50, 0.86,
          "A boundary that is only a convention is not a boundary; the "
          "separation is enforced by a test.", color=TXTDIM, size=6.3)
    save(fig, "fig_keystore")


# ---------------------------------------------------------------------------
def fig_handshake():
    fig, ax = canvas(W, 2.15)
    rows = [
        ("client_hello", "kem_pub, x25519_pub, nonce, cert", 0.78),
        ("server_hello", "kem_ct, x25519_pub, cert", 0.60),
        ("server_verify", "signature over the transcript so far", 0.42),
        ("client_verify", "signature over the transcript so far", 0.24),
    ]
    label(ax, 0.14, 0.92, "CLIENT", color=ACCENT, size=6.6, weight="bold")
    label(ax, 0.86, 0.92, "SERVER", color=ACCENT, size=6.6, weight="bold")
    for name, detail, y in rows:
        client_to_server = name in ("client_hello", "client_verify")
        x1, x2 = (0.18, 0.82) if client_to_server else (0.82, 0.18)
        arrow(ax, x1, y + 0.03, x2, y + 0.03, color=ACCENT, lw=1.0)
        label(ax, 0.50, y + 0.03, name, color=TXT, size=6.8, weight="bold")
        label(ax, 0.50, y - 0.045, detail, color=TXTDIM, size=6.2)
    label(ax, 0.50, 0.06,
          "Each signature covers a transcript prefix that excludes the "
          "signature itself.", color=TXTDIM, size=6.2)
    save(fig, "fig_handshake")


# ---------------------------------------------------------------------------
def fig_record():
    fig, ax = canvas(W, 2.05)
    box(ax, 0.04, 0.55, 0.44, 0.26,
        "record frame\n\ntype, seq, ct", fc=PANEL, ec=ACCENT, tc=TXT, size=7.0)
    box(ax, 0.56, 0.55, 0.40, 0.26,
        "additional data\n\ndirection | seq |\ntranscript digest", fc=BG,
        ec=AMBER, tc=TXT, size=6.6)
    arrow(ax, 0.48, 0.68, 0.56, 0.68, color=AMBER)
    box(ax, 0.04, 0.14, 0.44, 0.22, "AES-256-GCM\ncounter nonce: 4 + 8 bytes",
        fc=BG, ec=EDGE, tc=TXTDIM, size=6.8)
    box(ax, 0.56, 0.14, 0.40, 0.22,
        "reordering rejected by seq;\nreplay onto another session rejected\n"
        "by the digest", fc=BG, ec=EDGE, tc=TXTDIM, size=6.4)
    arrow(ax, 0.26, 0.55, 0.26, 0.36, color=ACCENTDIM)
    arrow(ax, 0.76, 0.55, 0.76, 0.36, color=ACCENTDIM)
    save(fig, "fig_record")


# ---------------------------------------------------------------------------
def fig_sealed():
    fig, ax = canvas(W, 2.25)
    box(ax, 0.05, 0.66, 0.30, 0.20, "random data key\n32 bytes", fc=PANEL,
        ec=ACCENT, tc=TXT, size=6.8)
    box(ax, 0.05, 0.38, 0.30, 0.20, "AES-256-GCM\nthe payload", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.8)
    arrow(ax, 0.20, 0.66, 0.20, 0.58, color=ACCENTDIM)
    box(ax, 0.44, 0.52, 0.24, 0.20, "key-encryption key\nfrom the ML-KEM\n"
        "shared secret", fc=PANEL, ec=AMBER, tc=TXT, size=6.4)
    arrow(ax, 0.35, 0.76, 0.44, 0.64, color=AMBER)
    box(ax, 0.76, 0.52, 0.20, 0.20, "wrapped\ndata key", fc=BG, ec=ACCENT,
        tc=TXT, size=6.8)
    arrow(ax, 0.68, 0.62, 0.76, 0.62, color=AMBER)
    box(ax, 0.05, 0.10, 0.91, 0.16,
        "Stored on disk: the ML-KEM ciphertext, the wrapped data key, the "
        "payload ciphertext. The data key exists only in memory.",
        fc=BG, ec=EDGE, tc=TXTDIM, size=6.4)
    label(ax, 0.50, 0.01,
          "Three keys, because a KEM cannot encrypt an existing secret.",
          color=TXTDIM, size=6.3)
    save(fig, "fig_sealed")


# ---------------------------------------------------------------------------
def fig_audit():
    fig, ax = canvas(W, 2.35)
    ys = [0.74, 0.58, 0.42, 0.26]
    for i, y in enumerate(ys):
        box(ax, 0.04, y - 0.055, 0.40, 0.11,
            "entry %d\nhash %s" % (i, "a1b2c3"[:4] + "..."), fc=BG, ec=EDGE,
            tc=TXTDIM, size=6.2)
        if i:
            arrow(ax, 0.24, ys[i - 1] - 0.055, 0.24, y, color=ACCENT, lw=0.9)
    label(ax, 0.50, 0.16, "each entry commits to the hash of the one before",
          color=TXTDIM, size=6.3)
    box(ax, 0.56, 0.60, 0.40, 0.18, "Merkle root\n32 bytes over every entry",
        fc=PANEL, ec=ACCENT, tc=TXT, size=6.6)
    arrow(ax, 0.44, 0.74, 0.56, 0.72, color=ACCENTDIM)
    arrow(ax, 0.44, 0.26, 0.56, 0.64, color=ACCENTDIM)
    box(ax, 0.56, 0.30, 0.40, 0.18, "seal\nSLH-DSA over the root\nand the entry "
        "count", fc=BG, ec=AMBER, tc=TXT, size=6.6)
    arrow(ax, 0.76, 0.60, 0.76, 0.48, color=AMBER)
    label(ax, 0.50, 0.055,
          "The seal is verified after the chain:\n"
          "a root over stored hashes cannot detect an entry altered in place.",
          color=TXTDIM, size=6.1)
    save(fig, "fig_audit")


# ---------------------------------------------------------------------------
def fig_layers():
    fig, ax = canvas(W, 2.55)
    layers = [
        ("model", "proposes an intent. holds no key.", ACCENTDIM),
        ("signer", "holds the key. signs the intent.", ACCENTDIM),
        ("monitor", "decides. recomputes from the request.", ACCENT),
        ("channel", "carries the request. authenticates both ends.", ACCENT),
        ("trust domain", "one root you forged. nothing else.", AMBER),
    ]
    y = 0.80
    for name, text, col in layers:
        box(ax, 0.14, y - 0.075, 0.72, 0.13,
            "%s --- %s" % (name, text), fc=PANEL, ec=col, tc=TXT, size=6.8)
        y -= 0.155
    label(ax, 0.50, 0.02,
          "Each layer is separately testable and separately replaceable.",
          color=TXTDIM, size=6.3)
    save(fig, "fig_layers")


# ---------------------------------------------------------------------------
def main():
    for fn in (fig_permissions, fig_quantum_cost, fig_migration, fig_lattice,
               fig_slh_tree, fig_hybrid, fig_kem, fig_cert, fig_intent,
               fig_monitor, fig_keystore, fig_handshake, fig_record,
               fig_sealed, fig_audit, fig_layers):
        fn()


if __name__ == "__main__":
    main()
