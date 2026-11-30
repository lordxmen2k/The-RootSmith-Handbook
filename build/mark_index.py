#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an \\idx{entry} immediately after it, which is the house
convention (the mark prints nothing in the text and records the page).

Idempotent: a term already marked in a file is skipped.
"""
import re
import glob
import sys

# (index entry, regex)
TERMS = [
    ("Ancilla qubit", r"ancilla"),
    ("Autonomous error correction", r"autonomous (?:quantum )?error correction|autonomous QEC"),
    ("Bell state", r"Bell-like state|Bell state"),
    ("Bosonic code", r"bosonic code"),
    ("Break-even", r"break-even"),
    ("Cat code", r"cat code"),
    ("Colour code", r"colour code|color code"),
    ("Connectedness, all-to-all", r"all-to-all"),
    ("Correlated error", r"correlated error"),
    ("Crosstalk", r"crosstalk"),
    ("Cycle time", r"cycle time"),
    ("DARPA", r"DARPA"),
    ("Decoder", r"decoder"),
    ("Decoding latency", r"decoder latency|decoding latency"),
    ("Dennis, Kitaev, Landahl and Preskill", r"Dennis, Kitaev, Landahl"),
    ("Detection event", r"detection event"),
    ("Distance, code", r"code distance|distance-\d|distance \$d\$"),
    ("Encoding rate", r"encoding rate"),
    ("Error budget", r"error budget"),
    ("Fault tolerance", r"fault[- ]tolerant|fault tolerance"),
    ("Fowler, Mariantoni, Martinis and Cleland", r"Fowler, Mariantoni"),
    ("GKP code", r"GKP"),
    ("Google Quantum AI", r"Google Quantum AI"),
    ("Gross code", r"Gross code"),
    ("Helios", r"Helios"),
    ("IBM", r"IBM"),
    ("Leakage", r"leakage"),
    ("Leakage reduction unit", r"leakage reduction|LRU"),
    ("Logical error rate", r"logical error rate|LER"),
    ("Logical gate", r"logical gate|logical two-qubit Clifford"),
    ("Magic state", r"magic state"),
    ("Measurement, non-destructive", r"non-destructive"),
    ("Minimum-weight perfect matching", r"minimum-weight perfect matching|matching"),
    ("Neutral atom", r"neutral atom|neutral-atom"),
    ("Pauli error", r"Pauli error"),
    ("Physical error rate", r"physical error rate"),
    ("qLDPC code", r"qLDPC"),
    ("Quantum Benchmarking Initiative", r"Quantum Benchmarking Initiative|QBI"),
    ("Quantinuum", r"Quantinuum"),
    ("Repetition code", r"repetition code"),
    ("Shor code", r"Shor nine-qubit|Shor code"),
    ("Stabiliser", r"stabiliser"),
    ("Surface code", r"surface code"),
    ("Syndrome", r"syndrome"),
    ("Suppression factor", r"suppression factor"),
    ("Threshold", r"threshold"),
    ("Transversal gate", r"transversal"),
    ("Trapped ion", r"trapped[- ]ion|trapped ion"),
    ("Tesseract decoder", r"Tesseract"),
    ("Frontier decoder", r"Frontier"),
    ("Round-token transformer", r"round-token transformer"),
    ("Convolutional neural network decoder", r"convolutional neural network"),
    ("Utilities, of a code", r"utility-scale|utility"),
    ("Willow", r"Willow"),
    ("Bluvstein and colleagues", r"Bluvstein"),
    ("Xu and colleagues", r"Xu and colleagues"),
    ("Li and colleagues", r"Li and colleagues"),
    ("Ni and colleagues", r"Ni and colleagues"),
    ("Scaling law", r"scaling law"),
    ("Distillation", r"distillation"),
    ("Encoding, of a logical qubit", r"encodes? \?textit"),
    ("Ancilla measurement", r"syndrome extraction"),
    ("Cycle, of error correction", r"cycle of error correction"),
]

SKIP = re.compile(r"\\(code|texttt|path|label|ref|cite|idx)\{")
HEADING = re.compile(r"\\(?:sub)*section\{|\\chapter\{|\\caption\{|\\title\{")


def mark_file(path):
    src = open(path, encoding="utf-8").read()
    out = src
    added = 0
    for entry, pattern in TERMS:
        if ("\\idx{%s}" % entry) in out:
            continue
        rx = re.compile(pattern)
        pos = 0
        while True:
            m = rx.search(out, pos)
            if not m:
                break
            line_start = out.rfind("\n", 0, m.start()) + 1
            if HEADING.search(out[line_start:m.start()]):
                pos = m.end()
                continue
            prefix = out[max(0, m.start() - 40):m.start()]
            if SKIP.search(prefix) and not prefix.rstrip().endswith("\\"):
                pos = m.end()
                continue
            out = out[:m.end()] + "\\idx{%s}" % entry + out[m.end():]
            added += 1
            pos = m.end() + len("\\idx{%s}" % entry)
            break
    if added:
        open(path, "w", encoding="utf-8").write(out)
    return added


def main():
    dry = "--dry" in sys.argv
    total = 0
    for path in sorted(glob.glob("source/chapters/ch*.tex")):
        if dry:
            src = open(path, encoding="utf-8").read()
            n = sum(1 for e, _ in TERMS if "\\idx{%s}" % e not in src)
        else:
            n = mark_file(path)
        if n:
            print("%-30s %3d marks" % (path, n))
        total += n
    print("total marks:", total)


if __name__ == "__main__":
    main()
