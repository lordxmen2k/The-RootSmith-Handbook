# Zenodo deposit metadata — The RootSmith Handbook

The record for `10.5281/zenodo.24688919` is reserved. It has to be published
before the book is released: the number is printed on the cover, on the
copyright page and in the colophon.

## Record type

- **Resource type:** Book (publication, trade)
- **Publication date:** 2026-11-30
- **Language:** English
- **Creators:** Nelson Mc Kenzie, Gerald Enrique (Tico Internet LLC)
- **Publisher:** Tico Internet LLC
- **License:** Apache License 2.0 (`CC-BY-4.0` is *not* used)

## Title

The RootSmith Handbook: You Are the Certificate Authority, and Your Agent
Is Not

## Description

The handbook for a self-hosted post-quantum trust domain: a root you forge,
a channel you control, sealed data you can rewrap, and an AI agent kept
outside the authority.

Ordinary web security rests on three permissions that somebody else holds:
who may say a certificate is valid, who may say a name resolves, and who may
say a machine is trustworthy. For a clinic, a law firm or a research group
whose traffic never leaves the building, the first of those can be your own.

This book works through the whole construction. Part I explains what a trust
anchor is and what the quantum clock does to it. Part II develops ML-KEM,
ML-DSA and SLH-DSA from first principles, with the sizes and security
categories quoted out of the standards themselves, and explains why the
hybrid construction is the right answer. Part III builds the trust domain:
the root, the certificate format, the signed intent, the reference monitor
and the key custody seam. Part IV takes the protocols apart frame by frame.
Part V is the operating manual: installation, the trust anchor discipline,
three worked deployments, extending the system, and an honest ledger of what
the design does not stop.

The software is open source and published with the book at
`github.com/lordxmen2k/rootsmith`. It has two dependencies, no services and
no accounts. It has not been audited, and the book says so on the page that
describes the protocol.

176 pages, 6.00 × 9.00 inches, 16 figures and 18 tables.

## Subject headings

Computer security; Cryptography; Public key cryptography; Post-quantum
cryptography; Trust management; AI agents -- Security; Key management;
Hardware security modules; Audit trails.

## Files to upload

| File | What it is |
|---|---|
| `output/The-RootSmith-Handbook.pdf` | The book: 178 leaves, front and back covers included |
| `figures/cover_front.pdf` | The front cover, 6 × 9 in, for a separate deposit |
| `figures/cover_back.pdf` | The back cover, 6 × 9 in |

## Related identifiers

- The software: `github.com/lordxmen2k/rootsmith` (Apache-2.0)
- The author's other books, cited in the acknowledgments:
  `10.5281/zenodo.24635047`, `10.5281/zenodo.24659436`,
  `10.5281/zenodo.24642653`, `10.5281/zenodo.24664265`

## Note for the depositor

The number is held in one place in the build — `source/identity.tex` — and
is read by the book's preamble and by both cover documents. If the record
is published under a different number, the change is one edit and one
rebuild, and the build will fail if the page count in the colophon does not
converge.
