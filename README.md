# The RootSmith Handbook

**You Are the Certificate Authority, and Your Agent Is Not**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.24688919`

The handbook for a self-hosted post-quantum trust domain: a root you forge,
a channel you control, sealed data you can rewrap, and an AI agent kept
outside the authority.

---

## What this book is

Ordinary web security rests on three permissions that somebody else holds:
who may say a certificate is valid, who may say a name resolves, and who may
say a machine is trustworthy. For a clinic, a law firm or a research group
whose traffic never leaves the building, the first of those can be your own.

This book works through the whole construction, from the mathematics of the
primitives to the last line of the command line:

- **Part I** — what a trust anchor is, and what the quantum clock actually
  does to it. The three permissions, and why self-hosting is a requirement
  for some people and a fashion for others.
- **Part II** — ML-KEM, ML-DSA and SLH-DSA from first principles, with the
  sizes and the security categories quoted out of the standards themselves;
  X25519 and Ed25519; and why the hybrid construction is the right answer
  rather than a compromise.
- **Part III** — the trust domain: the root, the certificate format, the
  signed intent, the reference monitor, and the key custody seam.
- **Part IV** — the protocols, taken apart: the channel frame by frame, the
  sealed envelope, the audit log.
- **Part V** — running it: installation, the trust anchor discipline, three
  worked deployments, extending it, and the honest ledger of what the design
  does not stop.

## The source

The software this book describes is open source, and is published with it:

```
https://github.com/lordxmen2k/rootsmith
```

Two dependencies, no services, no accounts: `pqcrypto`, which wraps liboqs
and implements FIPS 203, 204 and 205, and `cryptography`, which provides
AES-256-GCM, X25519 and Ed25519. The demonstration runs the whole system
against itself and contacts nothing:

```sh
pip install pqcrypto
python -m rootsmith.demo
```

## What is in this repository

| Path | What it is |
|---|---|
| `source/` | The book's LaTeX sources: identity, preamble, front matter, sixteen chapters, back matter, and the two cover documents |
| `figures/` | The sixteen computed figures and the two cover plates |
| `build/` | The figure scripts, the cover script, the index marker and the layout sweep |
| `research/` | The research plan, the source ledger, and the record of the cover draw |
| `output/` | The built PDF, not tracked |
| `build.sh` | The build: XeLaTeX, makeindex, and the page-count loop that makes the colophon converge |

## Building it

```sh
./build.sh                 # the book
sh build/make_covers.sh    # the covers
python3 build/geometry_sweep.py   # the layout sweep
```

XeLaTeX is required. The build converges on the page count: the number in
the colophon is read, injected and re-read until it stops moving, and the
build fails loudly if it will not settle.

## Honest accounting

The software has **not** been audited. Its author is not a cryptographer.
The book says so on the page where the protocol is described rather than in
a footnote, and it says what the design does not stop: prompt injection is
not solved, a compromised host defeats everything here, the channel has not
been reviewed by anyone else, and the software is not for the public
internet.

## Licence

Apache License 2.0. See `LICENSE`.

## The author's other books

- *Nobody Has Checked: A Critical Audit of the Closest Attempt at P vs NP*
  (DOI `10.5281/zenodo.24635047`)
- *The Quantum Ledger: What Fault Tolerance Actually Costs*
  (DOI `10.5281/zenodo.24659436`)
- *Two Motions of One Electron: Orbital Motion, Spin, and the Coupling That
  Built Spintronics* (DOI `10.5281/zenodo.24642653`)
- *The Denominator: An Audit of the Benchmarks We Judge Models By*
  (DOI `10.5281/zenodo.24664265`)
