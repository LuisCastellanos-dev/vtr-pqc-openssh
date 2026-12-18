# Analysis and claim boundaries

The observed upgrade added `mlkem768nistp256-sha256` to the client capability list, but it was absent from the effective server KexAlgorithms list. The hybrid host signature was present in the client capability list and effective server configuration. Capability is not the same as offer or selection.

The run04/05/06 excerpts show the same server host-key offer list. The client's `order_hostkeyalgs` diagnostic shows hybrid algorithms preferred in 04/06 and original ordering retained in 05. The selected signature follows hybrid/classical/hybrid, while KEX is unchanged. This is consistent with the documented preference for known host-key types (ssh_config(5)). The certificate algorithm named in the diagnostic is not a claim that a certificate was used.

| Claim | Evidence state |
|---|---|
| Forced hybrid transport | REPRODUCED locally in reported runs 01/02 |
| Hybrid host-key selection without forcing | REPRODUCED locally in 04/06 |
| Trust-state sensitivity / A–B–A | REPRODUCED locally; exploratory |
| Older Linux client interoperability | OBSERVED_ONCE |
| Automatic UpdateHostKeys migration | NOT_EVALUATED |
| Authenticated user session / hybrid user authentication | NOT_EVALUATED (user login rejected) |
| Independent replication, downgrade resistance, cryptographic security proof | NOT_EVALUATED |

The experiment did not measure all post-quantum protections, symmetric cipher security, session rekey, historical trust migration, availability under adversarial conditions, or other protocols. Repetition on one host is not independent replication. The verifier only tests consistency of selected excerpts with stated outcomes. No statistical claim is made from seven convenience runs.

## Threat model: confidentiality versus authentication

The KEX and host signature serve different purposes. Hybrid ML-KEM/X25519 or SNTRUP761/X25519 key establishment is intended to resist passive harvest-now/decrypt-later attacks, conditional on the security of the hybrid construction, implementations, endpoints and symmetric transport. A classical Ed25519 host signature does not by itself make previously recorded hybrid-KEX traffic retrospectively decryptable. Its quantum-related risk in this SSH context is principally future active impersonation during a connection, once a sufficiently capable quantum adversary can forge signatures. Neither these experiments nor the log verifier establish cryptographic resistance.

Accordingly, report the negotiated protection as a pair: (KEX family, server authentication family), not a single PQ-safe flag. User authentication is a separate axis and was not tested successfully. All seven runs had a hybrid KEX; four selected a composite host signature and three a classical signature. These counts describe selected experimental conditions, not population frequencies.

## Documented mechanism and version change

The exact client option is [HostKeyAlgorithms in ssh_config(5)](https://man.openbsd.org/ssh_config#HostKeyAlgorithms). It describes reordering based on known host keys. The run04–06 diagnostic and actual offer lists support the mechanism at runtime. The 10.4 experimental opt-in is historical; the 10.6 release enables the composite algorithm under the new unsuffixed identifier. FreeBSD 15.2 generates the hybrid host keys on startup. Neither change guarantees selection on each connection. See [R1–R8](references.md).

Learning a new key and using it on the next connection are distinct outcomes. [UpdateHostKeys](https://man.openbsd.org/ssh_config#UpdateHostKeys) is the first existing mechanism to evaluate; no replacement is proposed. Since the original runs disabled it and did not authenticate the user, they cannot establish automatic migration. See [separate draft protocol](updatehostkeys-protocol.md).

The relationship to the VTR-MATH-004A research line is a conceptual analogy between a local capability and an end-to-end outcome, not a transfer of a mathematical result, theorem or experimental evidence between domains.
