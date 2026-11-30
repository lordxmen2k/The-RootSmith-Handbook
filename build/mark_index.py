#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an \\idx{entry} immediately after it, which is the house
convention (the mark prints nothing in the text and records the page).

The script is idempotent and safe to re-run: it removes every mark it has
placed before it places any, so a mark can never end up nested inside
another one. A nested \\index is a runaway recursion, and it is the kind of
defect that a build error points at without explaining.

Marks are not placed inside a \\\\label, \\\\caption, heading or \\\\item
argument, because those are written to an auxiliary file and read back,
and an \\index in that position expands again on the next run.

Usage: python3 build/mark_index.py
"""
import glob
import os
import re
import sys

# (index entry, regex)
TERMS = [
    ("AgentDojo", r"AgentDojo"),
    ("AES-256-GCM", r"AES-256-GCM"),
    ("All-zero shared secret", r"all-zero"),
    ("Anchor, trust", r"trust anchor|the anchor"),
    ("Attestation, remote", r"remote attestation|attestation service"),
    ("Certificate authority", r"certificate authorit"),
    ("Certificate Transparency", r"Certificate Transparency"),
    ("Channel, RSCP/1", r"RSCP/1"),
    ("Classical half", r"classical half"),
    ("Combiner, hybrid", r"combiner"),
    ("Composite signature", r"composite signature|composite cert"),
    ("Context digests", r"context digest"),
    ("CRQC", r"CRQC|cryptographically relevant quantum computer"),
    ("Cryptoperiod", r"validity window|cryptoperiod"),
    ("Diffie-Hellman, X25519", r"X25519"),
    ("Ed25519", r"Ed25519"),
    ("Effectuation denial", r"effectuation"),
    ("Expiry", r"expiry|expire"),
    ("FIPS 203", r"FIPS~? ?203"),
    ("FIPS 204", r"FIPS~? ?204"),
    ("FIPS 205", r"FIPS~? ?205"),
    ("Forward secrecy", r"forward secrecy"),
    ("Grant, policy", r"grant"),
    ("Hardware security module", r"HSM|hardware security module"),
    ("Hybrid key exchange", r"hybrid"),
    ("Implicit rejection", r"implicit rejection|implicit reject"),
    ("Inclusion witness", r"inclusion witness|witness"),
    ("Intent record", r"intent record"),
    ("Key derivation function", r"HKDF|key derivation"),
    ("Key encapsulation mechanism", r"key encapsulation"),
    ("KeyCustody", r"KeyCustody"),
    ("Keystore", r"keystore"),
    ("Lattice, module", r"module lattice|lattices?\b"),
    ("Learning with errors", r"learning with errors"),
    ("Merkle root", r"Merkle root|merkle root"),
    ("ML-DSA", r"ML-DSA"),
    ("ML-KEM", r"ML-KEM"),
    ("Monitor, reference", r"reference monitor|monitor disposes|monitor decides"),
    ("NIST IR 8547", r"IR~?8547"),
    ("PKCS number 11", r"PKCS"),
    ("Post-quantum cryptography", r"post-quantum"),
    ("Prompt injection", r"prompt injection|injection"),
    ("Progent", r"Progent"),
    ("Quantum computer, cryptographically relevant", r"quantum comput"),
    ("Randomised algorithm", r"Grover"),
    ("Revocation", r"revocation|revoke"),
    ("Root certificate", r"root certificate"),
    ("RFC 10024", r"RFC~?10024"),
    ("RFC 7748", r"RFC~?7748"),
    ("RFC 8785", r"RFC~?8785"),
    ("Shor's algorithm", r"Shor"),
    ("SLH-DSA", r"SLH-DSA"),
    ("Shrink-only rule", r"shrink-only|may only shrink|no wider"),
    ("Taint", r"taint"),
    ("Transcript", r"transcript"),
    ("Trust domain", r"trust domain"),
    ("Untrusted context", r"untrusted"),
    ("WOTS plus", r"WOTS\+"),
]

# A mark may not be placed inside one of these: the argument is written to
# an auxiliary file and read back, and an index command there expands
# again on the next run.
BLOCKED = re.compile(
    r"\\(label|caption|texttt|code|chapter|section|subsection|part|title|ref|eqref|pageref)\{"
    r"|\\item\[")
MARK = re.compile(r"\\idx\{[^{}]*\}")
VERB_START = re.compile(r"\\begin\{(codeblock|verbatim|leanquote)\}")
VERB_END = re.compile(r"\\end\{(codeblock|verbatim|leanquote)\}")
TABLE_START = re.compile(r"\\begin\{table\*?\}")
TABLE_END = re.compile(r"\\end\{table\*?\}")


def _bounded(pattern):
    """Give every alternative of a pattern word boundaries.

    Without them a mark can land in the middle of a word, which reads as
    a typo and, worse, splits the word across the mark.
    """
    out = []
    for part in pattern.split("|"):
        if part.startswith("\b") or part.endswith("\b"):
            out.append(part)
        else:
            out.append(r"\b%s\b" % part)
    return "|".join(out)


def strip_marks(text):
    """Remove every mark, including a mark nested inside another."""
    previous = None
    while previous != text:
        previous = text
        text = MARK.sub("", text)
    return text


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ch = os.path.join(root, "source", "chapters")
    files = sorted(glob.glob(os.path.join(ch, "ch*.tex")))
    total = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        text = strip_marks(text)
        lines = text.split("\n")
        # A verbatim region is literal: a mark placed inside it would be
        # printed as text, and would not be an index mark at all.
        verbatim = False
        in_table = False
        for entry, pattern in TERMS:
            placed = False
            for n, line in enumerate(lines):
                if verbatim:
                    if VERB_END.search(line):
                        verbatim = False
                    continue
                if VERB_START.search(line):
                    verbatim = True
                    continue
                if in_table:
                    if TABLE_END.search(line):
                        in_table = False
                    continue
                if TABLE_START.search(line):
                    in_table = True
                    continue
                if line.lstrip().startswith("%"):
                    continue
                if BLOCKED.search(line):
                    continue
                # Never place a mark inside a mark that is already
                # there. A nested index is a runaway recursion.
                spans = [m.span() for m in MARK.finditer(line)]
                match = None
                for candidate in re.finditer(_bounded(pattern), line):
                    if any(a <= candidate.start() < b for a, b in spans):
                        continue
                    match = candidate
                    break
                if not match:
                    continue
                lines[n] = (line[:match.end()]
                            + ("\\idx{%s}" % entry)
                            + line[match.end():])
                placed = True
                break
            if placed:
                total += 1
        text = "\n".join(lines)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    print("marks inserted:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
