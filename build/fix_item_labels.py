#!/usr/bin/env python3
"""
Repair the optional arguments of \\item in the book's list environments.

Two defects arise from writing \\item[label] by hand:

  1. In a mythbox (an itemize inside a tcolorbox) the optional argument
     must not be used at all, because the tcolorbox reads its body as a
     macro argument and the bracket confuses it. The house idiom is
     \\item \\textbf{...} with no bracket.

  2. In a description list the label must be the whole optional
     argument, and it must close on the same source line. Where the
     label was written without a closing bracket, the item body was
     left inside the argument.

The repair is deliberately conservative: it scans for the closing
bracket at brace depth zero and refuses to cross another \\item[, so a
malformed item can never swallow its neighbour. Where the closing
bracket is missing, the body runs to the next blank line or the next
item, whichever comes first.

Usage: python3 build/fix_item_labels.py [file ...]
"""
import glob
import re
import sys

ITEM_RE = re.compile(r"\\item\[")
ENV_RE = re.compile(r"\\begin\{(commonmyths|mythbox|itemize|description)\}"
                    r"|\\end\{(commonmyths|mythbox|itemize|description)\}")
BOLD_RE = re.compile(r"\s*\\textbf\{")

ITEMIZE_ENVS = ("commonmyths", "mythbox", "itemize")


def scan_close(s, i):
    """i is just past '['. Return the index of the matching ']' at brace
    depth zero, or -1 if another \\item[ is reached first."""
    depth = 0
    n = len(s)
    while i < n:
        # display-math delimiters are not brackets
        if s.startswith("\\[", i) or s.startswith("\\]", i):
            i += 2
            continue
        c = s[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif depth == 0:
            if c == "]":
                return i
            if s.startswith("\\item[", i):
                return -1
        i += 1
    return -1


def scan_brace(s, i):
    """i points at '{'. Return the index of the matching '}'."""
    depth = 0
    n = len(s)
    while i < n:
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def flatten(t):
    return re.sub(r"\s*\n\s*", " ", t).strip()


def body_end(rest):
    """The end of an item body that has no closing bracket: the next
    blank line or the next item, whichever comes first."""
    stop = len(rest)
    for pat in ("\n\n", "\\item[", "\\end{"):
        k = rest.find(pat)
        if 0 <= k < stop:
            stop = k
    return stop


def repair(text):
    out = []
    pos = 0
    stack = []
    while True:
        env_m = ENV_RE.search(text, pos)
        m = ITEM_RE.search(text, pos)
        if env_m and (not m or env_m.start() < m.start()):
            out.append(text[pos:env_m.end()])
            if env_m.group(1):
                stack.append(env_m.group(1))
            elif stack:
                stack.pop()
            pos = env_m.end()
            continue
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        ob = m.end()
        cb = scan_close(text, ob)
        in_itemize = bool(stack) and stack[-1] in ITEMIZE_ENVS

        # the label is the \textbf{...} group at the head of the argument
        mm = BOLD_RE.match(text[ob:ob + 40])
        label = None
        te = None
        if mm:
            tb = ob + mm.end() - 1
            te = scan_brace(text, tb)
            label = text[tb - (len("\\textbf{") - 1):te + 1]

        if cb >= 0:
            body = flatten(text[te + 1:cb]) if te is not None \
                else flatten(text[ob:cb])
            if in_itemize:
                rep = ("\\item " + label + " " + body) if (label and body) \
                    else ("\\item " + (label or flatten(text[ob:cb])))
            else:
                rep = ("\\item[" + label + "]\n" + body) if (label and body) \
                    else ("\\item[" + (label or flatten(text[ob:cb])) + "]")
            out.append(rep)
            pos = cb + 1
            continue

        # no closing bracket: the body runs on to the next item
        if te is None:
            out.append(text[m.start():ob])
            pos = ob
            continue
        start = te + 1
        # a stray closing brace where the closing bracket was meant
        if start < len(text) and text[start] == "}":
            start += 1
        rest = text[start:]
        stop = body_end(rest)
        body = flatten(rest[:stop])
        if in_itemize:
            rep = ("\\item " + label + " " + body) if (label and body) \
                else ("\\item " + (label or ""))
        else:
            rep = ("\\item[" + label + "]\n" + body) if (label and body) \
                else ("\\item[" + (label or "") + "]")
        out.append(rep)
        pos = start + stop
    return "".join(out)


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("source/chapters/*.tex")) + \
            ["source/frontmatter.tex", "source/backmatter.tex"]
    for f in files:
        s = open(f, encoding="utf-8").read()
        s2 = repair(s)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2)
            print("%-32s repaired" % f)


if __name__ == "__main__":
    main()
