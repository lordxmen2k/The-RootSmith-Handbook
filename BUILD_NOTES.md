# Build notes — The RootSmith Handbook

**Title:** *The RootSmith Handbook: You Are the Certificate Authority, and Your
Agent Is Not*
**Author:** Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC
**Edition:** 2026 First Edition · Apache License 2.0
**DOI:** `10.5281/zenodo.24688919`
**Facts current as of:** 30 November 2026, 14:20 UTC

---

## 1. Extent

| | |
|---|---|
| Pages | 170 text pages, plus the full-bleed front and back covers (172 leaves) |
| Words | 37,613 |
| Chapters | 16, in five parts |
| Figures | 16, all computed from the standards or the code |
| Tables | 18 |
| Glossary | 40 terms |
| Index | 58 headwords from 213 marked occurrences |
| Outline entries | 126 |
| Link annotations | 562 |
| Trim | 6.00 × 9.00 in |
| Fonts | Outfit, DejaVu Sans Mono, Fira Math — all embedded and subset |

## 2. The cover

The style was drawn **at random** from the fixed fourteen-item house pool.
The draw and the order are recorded in `research/cover_draw.json`.

- **Seed:** `435085905865830457`
- **First draw:** *blueprint / technical drawing* — accepted, no redraw.

The plate is a drawing sheet: a construction grid, the RSCP/1 handshake as a
sequence diagram, the sealed envelope broken into its three keys, dimension
lines, and a title block. The typography is set in LaTeX over the plate, so
the cover's lettering is the book's own face rather than an image's.

The front panel carries the full identity block: title, subtitle, author,
imprint, edition, licence and DOI. The back panel carries the blurb.

## 3. Verification

| Check | Result |
|---|---|
| `grep -c '^!' main.log` | 0 |
| `grep -c 'Missing character' main.log` | 0 |
| `grep -c 'Overfull' main.log` | 0 |
| `grep -c 'Warning' main.log` | 0 |
| `build/geometry_sweep.py` | 0 escaped words, 0 overlapping pairs, 0 stray markers, 0 brace imbalance |
| Fonts | 10 embedded subsets, no unembedded font |
| Pages | 172 leaves, every one rendered at 80 dpi and inspected on contact sheets |
| Bookmarks | 126 outline entries, matching the contents |
| Links | 562 annotations, all internal |

## 4. Defects found and fixed during the build

Each of these was a real fault in the sources, found by the build and the
sweep, and fixed at the cause.

1. **A `#` in the PDF keywords.** `PKCS#11` in `pdfkeywords` is an illegal
   parameter number in a macro argument. It is now `PKCS\#11`.
2. **Index marks nested inside index marks.** The marker placed a mark at
   the first occurrence of a term, and a later term could match inside the
   mark it had just written. A nested `\index` is a runaway recursion, and
   the build died with a TeX capacity error. The marker now strips every
   mark before it places any, and refuses to place a mark inside one.
3. **Index marks inside a `\label`, a heading, a `\caption` or an `\item`
   argument.** Those arguments are written to an auxiliary file and read
   back, where an `\index` expands again. The marker now skips them, and so
   do the tables and the verbatim regions.
4. **A mark in the middle of a word.** `expiry|expire` matched inside
   *expires*, and `Short` matched *Shor*. Every pattern now carries word
   boundaries.
5. **`\seqsplit` does not survive a `tabularx` body.** The house `\code`
   macro wraps `\seqsplit`, which breaks the input stack inside a table.
   The tables use `\texttt` with a hand-placed break opportunity instead.
6. **A grid loop that had lost its increment.** The cover plate's
   construction grid was written with a `while` loop whose increment line
   went missing in the file write. It drew millions of lines and consumed
   two and a half gigabytes before the process was killed. Both loops are
   now `for` loops over computed positions, which cannot spin.
7. **The recustom of the `verbatim` environment does not take effect** in
   this installation: a verbatim block came out at the normal size and did
   not break, and the command lines ran off the measure. An explicitly
   defined `codeblock` environment does work, and is what the book uses.
8. **Eleven tables were wider than the measure.** The fixed columns were
   `l`, which does not wrap, so a long identifier in the first column
   squeezed the text columns until they overflowed. The columns are now
   `p{}` with explicit widths, and the identifier columns carry break
   opportunities.
9. **Two tables did not fit on a page.** The limits ledger in the last
   chapter was 179 pt taller than the text block and LaTeX refused it. It
   is now two tables.
10. **A drafting artefact in the glossary.** An entry for a term the book
    never uses was left in from an earlier draft. Removed.
11. **The colophon did not say that the word count was words.** It now
    reads *171 pages, with full-bleed front and back covers; 37,551
    words.*
12. **A stray line of body text on each of the five part openers.** The
    comment inserted above each part title wrapped onto a second line, and
    only the first line was commented, so the second was typeset as text
    --- on a page of its own, after the part title. It read *domain is
    for.* The owner found it on page 2. Each part opener now carries the
    part title and nothing else, and the book is five pages shorter.
13. **The index marker wrote into comment lines.** It now skips them.
    Two of the five part comments had taken marks, and one chapter's
    header comment had taken one.
14. **A blank verso between the contents and the first part.** The book
    class starts the body on a right-hand page and inserts a blank verso
    to do it, which is right for a printed book and is a blank page
    carrying a stray folio in a PDF. The body now opens on the next page
    whatever the parity, and the book has no blank pages at all. The
    books in this set are a mixture on this point; the decision is
    recorded rather than inherited.
15. **The index was missing from the contents.** `\printindex` does not
    add itself, and the book had no entry for it. The entry is now
    added, and every back-matter entry in the contents was checked
    against the page it actually falls on.

## 5. One correction to the project this book describes

The RootSmith threat model stated that the channel had no forward secrecy,
and named an ephemeral Diffie-Hellman key per handshake as a fix that was
not implemented. It had been implemented since the first commit of the
channel: both peers generate a fresh ML-KEM key pair and a fresh X25519 key
pair for every handshake, the certificates carry signature keys only, and
the session-key derivation reads the transcript and the ephemeral shared
secret and nothing else.

The document was wrong and the code was right. The threat model was
corrected, a regression test was added that holds the property in place,
and the chapter that describes the channel now states the reason precisely:
the transcript is public and is only a salt, and the secret in the
derivation is the ephemeral shared secret.

## 6. Claims that are flagged, and why

- **SLH-DSA is not "unbreakable".** FIPS 205 §11 makes a resource claim,
  and says *claimed* three times in the paragraph. The book quotes it and
  keeps the word.
- **The quantum-adversary estimates are estimates.** The published figures
  for the resources needed to factor RSA-2048 moved by orders of magnitude
  between 2021 and 2026 because the accounting improved, not the machines.
  The book dates each one and says the trend is the point.
- **The agent-security measurements are from published work**, and are
  attributed to the paper that reports each one. The Progent figures
  (39.9 per cent to 1.0 per cent; 0.00 per cent against 1.02 per cent) are
  the most load-bearing numbers in the book and are cited to the paper.
- **The channel is not audited**, and the book says so on the page that
  describes the protocol.
- **Sealed data has no forward secrecy**, and the book says so in three
  places rather than once.
- **The counter-example for the "any" policy** is a mixed suite verified
  under `any`, which is as strong as its classical member.

## 7. Items for the owner

1. **The title and subtitle.** *The RootSmith Handbook: You Are the
   Certificate Authority, and Your Agent Is Not.* They make two checkable
   claims, and the book defends both. The title is one variable in
   `source/identity.tex`, and the cover reads it from there.
2. **The ISBN** is the placeholder `978-1-0000-0000-0`.
3. **The Zenodo record** for `10.5281/zenodo.24688919` must be published.
   The number is printed on the cover, the copyright page and the colophon.
   The deposit metadata is in `ZENODO_METADATA.md`.
4. **The repository URL** is printed on the copyright page and in the
   colophon: `github.com/lordxmen2k/The-RootSmith-Handbook`.
5. **The public content notice** is on its own page after the copyright
   page, as the standing rule requires for a work on cryptographic
   security.
6. **The software's own limits** are stated in the book rather than
   softened, including that the channel has had one reviewer and that the
   file keystore is not a hardware boundary.

## 8. Files

`source/identity.tex` — the single identity file, read by the book's
preamble and by both cover documents. The DOI is one variable.

`source/preamble.tex` — the house design system: the palette, the type
scale, the geometry, the card environments, the index and the hyperlink
setup.

`source/frontmatter.tex` — half-title, title page, copyright, public
content notice, dedication, epigraph, contents, figures, tables, preface
and how to use this book.

`source/chapters/ch01–ch16.tex` — the book. The part divisions are in the
first chapter of each part.

`source/backmatter.tex` — what's next, glossary, notes and references,
further reading, index, acknowledgments, about the author, colophon.

`build/make_figures.py` — the sixteen figures. `build/make_cover_art.py` —
the two cover plates. `build/mark_index.py` — the index marker.
`build/geometry_sweep.py` — the layout sweep. `build/make_covers.sh` — the
covers.

`research/PLAN.md`, `research/SOURCE_LEDGER.md`, `research/cover_draw.json`.
