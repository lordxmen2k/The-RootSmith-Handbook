# The RootSmith Handbook — research plan

**Working title:** *The RootSmith Handbook: You Are the Certificate Authority, and
Your Agent Is Not*
**Author:** Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC
**Edition:** 2026 First Edition · Apache License 2.0
**DOI:** `10.5281/zenodo.24688919`
**Facts current as of:** 30 November 2026

**Status:** research complete → structure fixed below → drafting.

---

## 1. The thesis

A trust anchor is a political object before it is a cryptographic one. RootSmith
is a working demonstration that a small organisation can hold its own root of
trust, run a post-quantum channel and a sealed-data vault on it, and keep an AI
agent inside a boundary the agent cannot argue with — with no certificate
authority, no browser root store, no cloud attestation service, no ledger and no
vendor relationship anywhere in the path.

The book's claim is therefore narrower than "quantum-safe" and larger than "a
toolkit": **the anchor is the product.** Everything else in the design is
subordinate to the discipline of holding one.

## 2. The reader

Two readings of the same page:

- **A technical implementer** who wants to build or run this class of system:
  formats, algorithms, message flows, key sizes, the exact contents of a
  certificate and an intent record, the CLI, the tests, the HSM seam.
- **A person responsible for the data** — a clinic manager, a law-firm partner,
  a lab lead — who wants to know what they are signing up for, what it costs in
  discipline, and what it does not protect them from.

Every chapter has to serve both. Mathematics is present and not dumbed down;
every concept is explained from first principles; the sidebars carry depth.

## 3. Scope

**In scope:** post-quantum key establishment and signatures; certificate formats
and trust anchors; symmetric sealing and rewrapping; audit logs and Merkle
proofs; key custody; a reference-monitor architecture for AI agents; and the
operational discipline of running all of it yourself.

**Out of scope:** the WebPKI (the book explains why RootSmith does not replace
it), DNSSEC (named, dated, and left alone), hardware manufacture, and any
claim about the security of the reference implementation itself (it is not
audited).

**Public content notice:** required. The subject is cryptographic security and
agent authorisation. Every fact comes from public standards, public
pre-prints and public repositories. Nothing here is classified.

## 4. The claim discipline (load-bearing)

These are the sentences the book must not say. Each has been checked against
the source material.

- RootSmith **does** have forward secrecy on the channel: the agreement keys are
  generated per handshake and discarded. Sealed data at rest **does not**,
  because rewrapping requires a long-term recipient key.
- SLH-DSA is **not** "unbreakable". FIPS 205 §11 makes a *resource* claim —
  the resources to break it are claimed to be greater than or equal to those to
  break a generic block cipher at the same category — and the standard itself
  frames it as a claim about a realistic model of computation, not a bit count.
- The hybrid construction does **not** mean "safe if one half survives". It
  means the session key is not recoverable from either half alone.
- ML-DSA is **not** proven secure; it rests on a reduction to worst-case lattice
  problems, which is a deep conjecture about algebra, not an impossibility
  proof.
- The channel is **not audited**. The reference implementation has had exactly
  one reviewer, its author. The book says so on the first page of the chapter
  that describes the protocol.
- Prompt injection is **not solved** by RootSmith. It is made *irrelevant to
  the blast radius*.
- A composite signature under an `"any"` policy is only as strong as its
  classical member after a CRQC exists.
- Non-rejection is not equivalence; a monitor that refuses nothing proves
  nothing.

## 5. Structure — five parts, sixteen chapters

Part I — Why (2)
1. **The Three Permissions You Were Never Given.** What a CA, a DNS root and a
   cloud attestation service actually authorise; what "self-hosted" buys and
   what it costs.
2. **The Clock That Matters.** Shor, Grover, the NIST standards, the transition
   timeline (NIST IR 8547), and the difference between a standard being
   published and it being deployed.

Part II — The Primitives (4)
3. **Lattices, and the Two Ways to Use Them.** Module lattices; ML-KEM
   (FIPS 203) and ML-DSA (FIPS 204) from first principles; the sizes, the
   categories, implicit rejection.
4. **The Claim That Is Not a Bit Count.** SLH-DSA (FIPS 205), the hypertree,
   §11, and what "not crackable" is allowed to mean.
5. **The Classical Half.** X25519 (RFC 7748) and Ed25519 (RFC 8032); the
   all-zero shared secret and why the check is yours to make.
6. **Two Secrets, One Key.** The hybrid (RFC 10024, RFC 9954) and the exact
   concatenation RootSmith uses.

Part III — The Trust Domain (4)
7. **The Root You Forge.** The anchor; the certificate document; why not
   X.509; composite signatures; the revocation problem the format does not
   solve.
8. **An Intent Is a Statement, Not a Request.** What a signed intent binds:
   request bytes, context digests, channel transcript.
9. **The Monitor Disposes.** Grants, shrink-only policy updates, recomputation
   from the request's own method and path, the taint check.
10. **The Keystore Is the Boundary.** The file backend, the `KeyCustody`
    interface, and moving it behind a PKCS#11 token.

Part IV — The Wires and the Vault (3)
11. **RSCP/1, Frame by Frame.** The handshake, the transcript, the record
    format, forward secrecy, the framer bug.
12. **Three Keys at Rest.** The wrapped data key, rewrapping without
    re-encryption, and the absence of forward secrecy.
13. **The Log, the Root, the Seal.** The hash chain, the Merkle root, the
    SLH-DSA seal, and publishing the anchor somewhere the adversary cannot
    rewrite it.

Part V — Running It (3)
14. **From Zero to a Working Domain.** Installing, refusing to fall back,
    forging a root, issuing a leaf, the CLI tour, the demo, the tests.
15. **Three Deployments.** A clinic, a law firm, a research group. What is the
    same, what is different, what each one gets wrong first.
16. **Extending It, and the Limits You Still Owe.** New algorithms, new
    backends, your own monitor rules; then the honest ledger of what the
    design does not stop, and the audit you still owe.

## 6. Figure plan (16)

`fig_permissions` the three permissions · `fig_quantum_cost` Grover/Shor
against symmetric strength · `fig_lattice` module lattice to KEM and DSA ·
`fig_kem` encaps/decaps with implicit rejection · `fig_slh_tree` hypertree ·
`fig_hybrid` two secrets one key · `fig_cert` certificate document anatomy ·
`fig_intent` intent record anatomy · `fig_monitor` monitor decision flow ·
`fig_keystore` custody seam and the HSM boundary · `fig_handshake` RSCP/1
timeline · `fig_record` record frame and AAD · `fig_sealed` three keys at rest ·
`fig_audit` chain, root, seal · `fig_migration` transition timeline ·
`fig_layers` the five layers.

## 7. Table plan (14)

`tbl_alg_registry` · `tbl_sizes` · `tbl_kem_params` · `tbl_mldsa_params` ·
`tbl_sldsa_params` · `tbl_categories` · `tbl_handshake` · `tbl_cert_fields` ·
`tbl_intent_fields` · `tbl_policy` · `tbl_cli` · `tbl_threat` ·
`tbl_deploy` · `tbl_dependencies`.

## 8. Source strategy

Primary sources only, for technical claims: NIST FIPS 203/204/205/197/186-5
and SP 800-57/800-131A/IR 8547 (downloaded to `research/sources/`, text
extracted, quoted from the extracted text); RFC 7748, 8032, 8392, 8446, 9180,
10024, 6962, 9162, 7512; the IETF drafts on agent identity and attestation;
the published agent-security literature with arXiv identifiers and DOIs; and
the RootSmith repository itself, which is the primary record for the software.

Secondary sources (trade press, vendor blogs) are used only for dated status
facts and are labelled as such.

Every load-bearing number is taken from the document itself and re-read from
the local extraction before it is written. Where two sources disagree, the
book states the disagreement.

## 9. Decision log

- **D1 — The book teaches the system, and points at the code.** Each chapter
  explains a design in enough detail to implement it independently, and names
  the released module that implements it. The book never paraphrases the
  repository's README; it is the explanation of the system the repository is
  an instance of.
- **D2 — One DOI variable.** `source/identity.tex`, read by the preamble and
  both covers.
- **D3 — No "the model is safe" claim.** The agent chapter says the model is
  untrusted and the monitor is the boundary.
- **D4 — The reversal in the subtitle.** "You Are the Certificate Authority,
  and Your Agent Is Not" — both halves are claims the book defends: the
  operator holds the anchor; the agent holds nothing.
- **D5 — Alternative titles considered:** "The RootSmith Handbook: Building a
  Post-Quantum Trust Domain Without Asking Permission"; "Nobody Holds the Key:
  Post-Quantum Trust Domains for People Who Do Not Trust Corporations". Both
  rejected as weaker or vaguer. The chosen title names the artefact and makes
  two checkable claims.

## 10. Open items for the owner

- The title and subtitle (flagged, not blocking; one variable to change).
- ISBN placeholder.
- The Zenodo record for `10.5281/zenodo.24688919` must be published by the
  owner; the book prints the number on the cover, the copyright page and the
  colophon.
