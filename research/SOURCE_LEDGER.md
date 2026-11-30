# The RootSmith Handbook — source ledger

Every source the book cites, with what it supports and how it was checked.

**Status key.**
`LOCAL` — the document was downloaded, converted to text, and the quoted fact
was read out of the local extraction.
`REF` — a publication with a DOI, arXiv identifier or RFC number, carried in
from the earlier research passes and re-checked against the identifier.
`REPO` — the RootSmith repository itself, which is the primary record for the
software.
`TODO` — identified but not yet read; nothing rests on it.

---

## A. Standards and primary technical documents (LOCAL)

| # | Document | Supports | Status |
|---|---|---|---|
| S1 | NIST, *FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard*, published 13 August 2024. `research/sources/fips203.pdf` | ML-KEM parameter sets (Table 2), sizes (Table 3), decapsulation failure, implicit rejection (§7.4, Algorithm 16/18) | LOCAL |
| S2 | NIST, *FIPS 204: Module-Lattice-Based Digital Signature Standard*, published 13 August 2024. `research/sources/fips204.pdf` | ML-DSA-44/65/87 key and signature sizes, parameter sets | LOCAL |
| S3 | NIST, *FIPS 205: Stateless Hash-Based Digital Signature Standard*, published 13 August 2024. `research/sources/fips205.pdf` | SLH-DSA parameter sets (Table 2), the §11 security-strength claim, the message-bound-signature caveat | LOCAL |
| S4 | NIST, *FIPS 197: Advanced Encryption Standard*, `research/sources/fips197.pdf` | AES-256, the 128-bit block, the key schedule | LOCAL |
| S5 | NIST, *FIPS 186-5: Digital Signature Standard*, `research/sources/fips186-5.pdf` | the classical signature algorithms RootSmith keeps as the second half | LOCAL |
| S6 | NIST, *SP 800-57 Part 1 Rev. 5: Key Management*, `research/sources/sp800-57.pdf` | security strength categories 1/3/5, key protection and cryptoperiod concepts | LOCAL |
| S7 | NIST, *SP 800-131A Rev. 3 (initial public draft)*, `research/sources/sp800-131a.pdf` | the transition table for classical algorithms | LOCAL |
| S8 | NIST, *IR 8547: Transition to Post-Quantum Cryptography Standards*, final, 27 October 2026. `research/sources/ir8547.pdf` | the deprecation schedule and the "transition, do not wait" policy | LOCAL |
| S9 | RFC 7748, *Elliptic Curves for Security*, §6.1 | X25519; the all-zero shared secret; the small-order-point explanation; the constant-time OR check | LOCAL |
| S10 | RFC 8032, *Edwards-Curve Digital Signature Algorithm (EdDSA)*, §5.1 | Ed25519 | LOCAL |
| S11 | RFC 8392, *The Application-Layer Protocol (ALP) for DNS* — no; used for: RFC 8446 §4.4.3 | the TLS 1.3 `CertificateVerify` structure and the transcript prefix | LOCAL |
| S12 | RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3* | the transcript hash, the key schedule, `CertificateVerify` | LOCAL |
| S13 | RFC 10024, *Post-quantum hybrid ECDHE-MLKEM Key Agreement for TLSv1.3* | the hybrid construction; the concatenation of the classical and post-quantum secrets | LOCAL |
| S14 | RFC 9180, *Hybrid Public Key Encryption* | the HPKE construction, for comparison with RootSmith's three-key sealing | LOCAL |
| S15 | RFC 6962, *Certificate Transparency* and RFC 9162, *Certificate Transparency Version 2.0* | the append-only public log that already does what "a blockchain PKI" was reaching for | LOCAL |
| S16 | RFC 7512, *PKCS#11 URI Scheme* | naming objects in an HSM or token | LOCAL |
| S17 | RFC 9334, *Remote ATtestation procedureS (RATS) Architecture* | the attestation model RootSmith refuses to depend on | LOCAL |
| S18 | RFC 9794, *Terminology for POST-Quantum Cryptography* | the vocabulary (hybrid, combiner, key establishment) | LOCAL |

## B. The software (REPO)

| # | Artefact | Supports |
|---|---|---|
| R1 | `src/rootsmith/pqc.py` | the algorithm registry, the refusal to downgrade, `x25519_agree` and the degenerate-secret check |
| R2 | `src/rootsmith/cert.py` | the certificate document, subject keys versus issuer signatures, `signer_algorithms` |
| R3 | `src/rootsmith/intent.py` | the intent record: request digest, context digests, transcript digest |
| R4 | `src/rootsmith/monitor.py` | grants, `Policy.narrowed()`, recomputation of the action from the request |
| R5 | `src/rootsmith/keystore.py` | the file backend and the `KeyCustody` interface |
| R6 | `src/rootsmith/channel.py` | RSCP/1: the handshake, the transcript, the record format, forward secrecy |
| R7 | `src/rootsmith/sealed.py` | the three-key envelope and rewrapping |
| R8 | `src/rootsmith/audit.py` | the chain, the Merkle root, the SLH-DSA seal |
| R9 | `src/rootsmith/agent.py` | the model-facing surface and the scrubber |
| R10 | `src/rootsmith/canon.py` | the RFC 8785 subset; the rejection of floating point |
| R11 | `tests/` | 71 tests, including `tests/test_forward_secrecy.py` |
| R12 | `docs/THREAT-MODEL.md`, `docs/ARCHITECTURE.md`, `docs/DEPENDENCIES.md` | the threat model, the layering, the dependency ledger |

## C. The agent-security literature (REF)

| # | Citation | Supports |
|---|---|---|
| A1 | Paul, R. K. and Nandy, S., *Beyond Single-Model Injection: A Threat Model and Defense Architecture for Prompt Injection in Multi-Agent Systems*, arXiv:2609.22949 (19 September 2026) | the multi-agent injection measurement; the narrate-then-comply observation |
| A2 | Abdelnabi, S. and Bagdasarian, E., *MCP Tool Poisoning in Agentic AI Frameworks: A Cross-Framework Measurement Study*, ACM AIWASS 2026, DOI 10.1145/3847352.3848107 | the 22.9% aggregate attack success rate across a 9,720-cell matrix |
| A3 | Shi, T. et al., *Progent: Programmable Privilege Control for LLM Agents*, arXiv:2504.11703 | symbolic privilege rules; the action space may only shrink; the 39.9% → 1.0% result |
| A4 | Debenedetti, E. et al., *Defeating Prompt Injections by Design*, arXiv:2503.18813 | CaMeL; the capability-separation argument |
| A5 | Das, S., *Secure AI Execution-Finality ... Part 7*, draft-das-agent-tool-integrity-00 (26 October 2026) | the effectuation-denial invariant; an individual submission, not a standard |
| A6 | Fett, D. et al., *OAuth 2.0 Demonstrating Proof of Possession (DPoP)*, RFC 9449 | sender-constrained tokens |
| A7 | Jones, M. et al., *Proof-of-Possession Key Semantics for JWTs*, RFC 7800 | proof of possession |
| A8 | *Adaptive Evaluation of Out-of-Band Defenses Against Prompt Injection in LLM Agents*, arXiv:2606.26479 | adaptive attacks recovering the residual |
| A9 | *AutoDojo: A Generative Benchmark for Evaluating Prompt Injection Defenses in LLM Agents*, arXiv:2606.15057 | the generative benchmark for defences |
| A10 | *GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines*, arXiv:2606.09935 | injection in a software-delivery pipeline |
| A11 | *Where Agent Defenses Fail: A Case Study of Policy Compositions and Measurement Limits*, arXiv:2611.31541 | why the measured defences fail |
| A12 | *Caught in the Act(ivation)*, arXiv:2606.04141 | credential exfiltration by agents |
| A13 | *Technical Report: Exploring the Emerging Threats of the Agent Skill Ecosystem*, arXiv:2605.28588 | the skill ecosystem |
| A14 | *When the Agent Becomes the Kernel*, arXiv:2609.23700 | the systemisation |
| A15 | US Department of Commerce, NIST, *Request for Information Regarding Security Considerations for Artificial Intelligence Agents*, 91 FR 698 (8 January 2026), docket NIST-2025-0035 | the regulatory frame; 937 docket comments |
| A16 | NIST, *Summary Analysis of Responses to the RFI...*, NIST AI 800-5 (18 May 2026) | the consensus that model-level defences are insufficient |
| A17 | OWASP GenAI Security Project, *Top 10 for Agentic Applications 2026* (9 December 2025) | the practitioner frame |
| A18 | Sheffer, Y. et al., *Using Attestation in TLS and DTLS*, draft-fossati-seat-early-attestation-09 | early attestation in the transport |
| A19 | Sheffer, Y. et al., *Security Goals and Use Cases for Integrating Remote Attestation with Secure Channel Protocols*, draft-ietf-seat-use-cases-02 | the attestation use cases |
| A20 | Reddy, T. K. et al., *Workload Identity Options for Attested TLS in Confidential Computing*, draft-reddy-seat-cc-workload-identity-00 | attested workload identity |
| A21 | Moore, *Context Manifests for the CIRIS Agent Trace*, draft-moore-scitt-ciris-trace-context-00 | context provenance manifests |
| A22 | Nandakumar, S. et al., *OAuth 2.0 Token Exchange with Actor-Bound Tokens*, draft-nandakumar-oauth-actor-bound-token-exchange-00 | actor-bound tokens |
| A23 | Sharif, R., *Agent Public Key Infrastructure (APKI)*, draft-sharif-apki-agent-pki-01 | agent PKI proposals |
| A24 | Prakash, S., *Agent Identity Protocol (AIP)*, draft-prakash-aip-01 | verifiable delegation |
| A25 | Uppalapati, *Post-Quantum Requirements for Software and AI Agent Identity*, draft-uppalapati-wimse-pq-agent-identity-01 | post-quantum agent identity |
| A26 | Durga, R. K., *Post-Quantum Hybrid Cryptographic Delegation Chains...*, draft-durga-pquip-pqc-agentic-delegation-02 | hybrid delegation chains |
| A27 | MCP, *Authorization*, specification version 2026-07-28 | the authorization surface the agent meets |
| A28 | Campbell, R., *Agentic Cryptographic Debt*, Computers 15(9), 625 (2026), DOI 10.3390/computers15090625 | the 0-of-56 result; failure moved into a build-passing artefact |
| A29 | Campbell, R., *Post-Quantum Cryptography Migration for Agentic AI Systems*, Computers 15(7), 434 (2026) | migration mechanics |
| A30 | *Protecting Context and Prompts: Deterministic Security for LLM Applications*, arXiv:2602.10481 | deterministic context protection |

## D. The PKI and migration literature (REF)

| # | Citation | Supports |
|---|---|---|
| P1 | Laurie, B. et al., *Certificate Transparency*, RFC 6962 (June 2013); RFC 9162 | the append-only log that already exists |
| P2 | Kubilay, M. et al., *CertLedger: A New PKI Model with Certificate Transparency based on Blockchain*, IACR ePrint 2018/1071 | the blockchain-PKI proposal, and its own admission about revocation |
| P3 | Kwiatkowski, K. et al., *Post-quantum hybrid ECDHE-MLKEM Key Agreement for TLSv1.3*, RFC 10024 (August 2026) | the hybrid |
| P4 | Stebila, D. et al., *Hybrid key exchange in TLS 1.3*, RFC 9954 (July 2026) | the combiner design |
| P5 | Massimo, J. et al., *Internet X.509 PKI — Algorithm Identifiers for ML-DSA*, RFC 9881 (October 2025) | why a bespoke format was needed |
| P6 | CA/Browser Forum, minutes of the Server Certificate Working Group, 22 October 2026 | the ML-DSA ballot leaving the tracking list |
| P7 | CA/Browser Forum, *Ballot SC081v3*, adopted 11 April 2025 | the validity-period reduction schedule |
| P8 | NIST, *Transition to Post-Quantum Cryptography Standards*, NIST IR 8547 (final, 27 October 2026) | the transition schedule |
| P9 | Gidney, C. and Ekerå, M., *How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits*, Quantum 5, 433 (2021), arXiv:1905.09749 | the cost of breaking RSA |
| P10 | Gidney, C., *How to factor 2048 bit RSA integers with less than a million noisy qubits*, arXiv:2505.15917 (2025) | the improved estimate |
| P11 | Webster, P. et al., *The Pinnacle Architecture*, arXiv:2602.11457 (2026) | the LDPC-code estimate; 100,000 physical qubits |
| P12 | Google Quantum AI and Collaborators, *Quantum error correction below the surface code threshold*, Nature 638, 920–926 (29 January 2025) | the logical-qubit record |
| P13 | Internet Security Research Group / Let's Encrypt, *A Post-Quantum Future for Let's Encrypt* (3 June 2026) | the WebPKI migration in practice |
| P14 | Cloudflare, *Building a post-quantum certificate authority with Merkle Tree Certificates* (29 September 2026) | the alternative to X.509 |
| P15 | Benjamin, D. et al., *Merkle Tree Certificates*, draft-ietf-plants-merkle-tree-certs-08 | the certificate structure |
| P16 | 45 CFR 164.312, *HIPAA Security Rule — Technical safeguards* | what a clinic is actually required to do |
| P17 | HHS, *HIPAA Security Rule To Strengthen the Cybersecurity of ePHI*, proposed rule, 90 FR 898 (6 January 2025) | the direction of travel |

## E. Identified, not yet read (TODO — nothing rests on these)

- Quantum Zeitgeist logical-qubit leaderboard (secondary compilation; the range
  of current logical-qubit counts only).
- The PostQuantum.com and Cloudflare status tables (secondary; the existence of
  the X25519MLKEM768 defaults only, cross-checked against the browser vendors'
  own release notes before any number is printed).
- The remaining PQCMigrate-Bench and zk-X509 material.

---

## Verification method

1. Every technical number in the book is read out of a local extraction of the
   document that states it, not from a summary, a press release or a cached
   memory. The extraction is kept in the repository so the reading can be
   repeated.
2. Every citation carries an identifier that resolves: an RFC number, a DOI,
   an arXiv identifier, a NIST document number, or a repository path.
3. Where two independent sources disagree, the book says so and cites both.
4. Claims about the software are checked against the code, not against the
   project's own documentation. Where the documentation and the code
   disagreed — as they did once, about forward secrecy — the code is right and
   the documentation is corrected.
