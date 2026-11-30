# Zenodo deposit metadata — The RootSmith Handbook

The record for `10.5281/zenodo.24688919` is reserved. It has to be published
before the book is released: the number is printed on the cover, on the
copyright page and in the colophon.

Everything below is paste-ready. The **Description** field takes Markdown, so
the bold survives.

---

## Title

The RootSmith Handbook: You Are the Certificate Authority, and Your Agent Is Not

## Description

**Your own post-quantum trust domain: a root you forge, a channel you control, an AI agent kept outside the authority.**

Every TLS connection you make rests on a chain of signatures that begins at a **root certificate compiled into a program on your machine**. Somebody decided that the bytes in that file constitute a trusted statement about the identity of a server. **Nobody elected them.** That is the arrangement working as designed — and it is also a **permission**, one of three that an ordinary deployment hands to somebody else: who may say a certificate is valid, who may say a name resolves, and who may say a machine is trustworthy.

For a clinic, a law firm or a research group whose traffic never leaves the building, **the first of those can be your own.**

**The RootSmith Handbook** is the working description of that arrangement, from the mathematics of the primitives to the last line of the command line. It develops **ML-KEM, ML-DSA and SLH-DSA from first principles**, with the sizes and the security categories quoted out of the standards themselves — FIPS 203, 204 and 205, read in the original. It specifies the **certificate format**, the **signed intent**, the **reference monitor's rules**, the **channel's frames**, the **sealed envelope** and the **audit log** in enough detail to implement. It takes the reader from an empty directory to a working trust domain at a keyboard, and then into **three worked deployments** — a clinic, a law firm, a research group — and what each of them gets wrong first.

**What the book refuses to claim matters as much as what it claims.** The channel **has not been audited**; it is not for the public internet, and the book says so on the page that describes the protocol rather than in a footnote. **Prompt injection is not solved**, and no signature scheme will solve it: the mitigation is the architecture, not detection — a persuaded model can propose anything, and cannot produce an effect the monitor did not derive from the request bytes. **Sealed data at rest has no forward secrecy**, because rewrapping requires a long-term key, while the channel does, because its agreement keys are ephemeral. FIPS 205 §11 is quoted with the standard's own word — *claimed*.

The software is **open source and published with the book**: two dependencies, no services, no accounts, no telemetry, no certificate authority, no browser root store, no ledger.

**170 pages · 16 chapters in five parts · 16 figures · 18 tables · Apache License 2.0**

## Creators

- **Name:** Nelson Mc Kenzie, Gerald Enrique
- **Affiliation:** Tico Internet LLC
- **ORCID:** *(to be supplied — the deposit is better with one, and it is the same ORCID as on the other four records)*

## Fields

| Field | Value |
|---|---|
| Upload type | Publication → Book |
| Publication date | 2026-11-30 |
| Publisher | Tico Internet LLC |
| Language | English |
| Version | v1 |
| Rights | Open access |
| Licence | Apache License 2.0 |
| Resource type | Book |

## Keywords

### The twenty search terms

**Ten generic** — what a reader who does not know this book would type:

1. post-quantum cryptography
2. quantum-safe encryption
3. quantum computing
4. network security
5. public key infrastructure
6. certificate authority
7. key management
8. AI agent security
9. prompt injection
10. data privacy

**Ten specific** — the vocabulary of this project, which nothing else in the
index carries:

1. RootSmith
2. RSCP/1 protocol
3. ML-KEM-768
4. ML-DSA-65
5. SLH-DSA
6. hybrid key exchange RFC 10024
7. reference monitor for AI agents
8. forward secrecy channel
9. trust anchor forgery
10. sealed envelope rewrapping

### The full keyword field

post-quantum cryptography; ML-KEM; ML-DSA; SLH-DSA; X25519; Ed25519; hybrid key exchange; trust anchor; root of trust; certificate authority; self-hosted security; reference monitor; AI agent security; prompt injection; key custody; hardware security module; PKCS#11; certificate transparency; audit log; RFC 10024; FIPS 203; FIPS 204; FIPS 205

## Related identifiers

**The software the book describes** — relation *IsSupplementTo*:

| Identifier | Type | Scheme |
|---|---|---|
| `github.com/lordxmen2k/rootsmith` | Software | GitHub |

**The author's earlier books, which this one cites** — relation *References*:

| Identifier | Type | Scheme |
|---|---|---|
| `10.5281/zenodo.24635047` | Other | DOI |
| `10.5281/zenodo.24659436` | Other | DOI |
| `10.5281/zenodo.24642653` | Other | DOI |
| `10.5281/zenodo.24664265` | Other | DOI |

**The standards the book rests on** — relation *References*. Every one of
these identifiers was checked and resolves:

| Identifier | Type | Scheme |
|---|---|---|
| `10.6028/NIST.FIPS.203` | Other | DOI |
| `10.6028/NIST.FIPS.204` | Other | DOI |
| `10.6028/NIST.FIPS.205` | Other | DOI |
| `10.6028/NIST.IR.8547` | Other | DOI |
| `10.6028/NIST.SP.800-57pt1r5` | Other | DOI |
| `10.17487/RFC10024` | Other | DOI |
| `10.17487/RFC7748` | Other | DOI |
| `10.17487/RFC8032` | Other | DOI |
| `10.17487/RFC8785` | Other | DOI |
| `10.17487/RFC9162` | Other | DOI |
| `10.17487/RFC9180` | Other | DOI |
| `10.17487/RFC9334` | Other | DOI |
| `10.17487/RFC9881` | Other | DOI |
| `10.17487/RFC10073` | Other | DOI |

## Files to upload

| File | What it is |
|---|---|
| `output/The-RootSmith-Handbook.pdf` | The book: 172 leaves, front and back covers included |
| `figures/cover_front.pdf` | The front cover, 6 × 9 in, for a separate deposit |
| `figures/cover_back.pdf` | The back cover, 6 × 9 in |

## Note for the depositor

The number is held in one place in the build — `source/identity.tex` — and
is read by the book's preamble and by both cover documents. If the record is
published under a different number, the change is one edit and one rebuild,
and the build will fail if the page count in the colophon does not converge.
