#!/usr/bin/env python3
"""
Place the book's figure environments in the chapter sources.

Each figure is inserted immediately before a named anchor. The script is
idempotent: a chapter that already carries a figure's label is skipped,
so it can be re-run after a chapter is edited.

Usage: python3 build/insert_figures.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / "source" / "chapters"

# (chapter file, anchor to insert before, stem, width, caption)
PLACEMENTS = [
    ("ch07.tex", "\\section{The decomposition, instance by instance}",
     "fig_ladder", "0.95\\textwidth",
     "The effective fraction of the benchmark that still discriminates, "
     "as the comparison set narrows. Over the whole pool of 134 Verified "
     "submissions the benchmark is in good health; at the top two it has "
     "almost nothing left to say about them. Computed from the "
     "leaderboard snapshot retrieved on 30 July 2026."),
    ("ch07.tex", "\\section{The other splits say the same thing}",
     "fig_decomposition", "0.95\\textwidth",
     "The five hundred instances of SWE-bench Verified divided three ways. "
     "At the top ten, 285 instances are solved by all of them and 51 by "
     "none, leaving 164 that carry the ordering. At the top two, 36."),
    ("ch08.tex", "\\section{What the numbers say}", "fig_nesting",
     "0.95\\textwidth",
     "Observed nesting against the baseline the scores alone imply. The "
     "excess is largest for the weakest systems and smallest for the "
     "strongest, which is the opposite of what specialisation would "
     "produce."),
    ("ch09.tex", "\\section{What a paired test does}", "fig_discordance",
     "0.95\\textwidth",
     "The whole problem in three numbers. Adjacent systems differ, in "
     "total, by one instance out of five hundred; they disagree on a "
     "median of sixty-one instances; and separating a one-instance gap "
     "would take about 734,000 instances per system."),
    ("ch10.tex",
     "\\section{The counter-test, which is what makes it a diagnosis}",
     "fig_splits", "0.95\\textwidth",
     "The same test on all four splits. Where the leading submissions "
     "still span a wide range of ability, the pairs separate; where they "
     "have converged, none do."),
    ("ch11.tex", "\\section{Which is why the design has to change}",
     "fig_budget", "0.95\\textwidth",
     "The instance budget needed to detect a given difference, against "
     "the five hundred the benchmark has. The curve reproduces the "
     "published figure of about 734,000 instances for a one-instance gap."),
    ("ch19.tex", "\\section{How much of it there is}", "fig_contamination",
     "0.95\\textwidth",
     "What the leaked examples are worth. Bars are the points each base "
     "model loses on the Anti-Hack score, which recomputes the benchmark "
     "with every leaked example marked wrong; markers are the per cent "
     "of HumanEval and OpenBookQA that leak outright."),
    ("ch20.tex", "\\section{What the audit found}",
     "fig_funnel", "0.95\\textwidth",
     "From the curation to the audit. The benchmark was built by removing "
     "two thirds of what it annotated; two years later, an audit of the "
     "hard tail found most of the remainder defective."),
    ("ch13.tex", "\\section{The ranges in full}", "fig_ranges", "0.95\\textwidth",
     "What moves a score on this leaderboard. The within-model scaffold "
     "range is larger than the entire spread of the top thirty, and the "
     "spread is larger than the replication floor for a single pair "
     "submitted twice."),
]


def main():
    missing = []
    for fn, anchor, stem, width, caption in PLACEMENTS:
        p = CH / fn
        if not p.exists():
            missing.append("%s: no such file" % fn)
            continue
        s = p.read_text(encoding="utf-8")
        label = "\\label{fig:%s}" % stem
        if label in s:
            print("%-12s %-18s already placed" % (fn, stem))
            continue
        if anchor not in s:
            missing.append("%s: anchor not found -> %s" % (fn, anchor))
            continue
        block = (
            "\\begin{figure}[htbp]\n"
            "\\centering\n"
            "\\includegraphics[width=%s]{../figures/%s.pdf}\n"
            "\\caption{%s}\n"
            "%s\n"
            "\\end{figure}\n\n" % (width, stem, caption, label)
        )
        s = s.replace(anchor, block + anchor, 1)
        p.write_text(s, encoding="utf-8")
        print("%-12s %-18s placed" % (fn, stem))
    if missing:
        print("\nNOT PLACED:")
        for m in missing:
            print("  ", m)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
