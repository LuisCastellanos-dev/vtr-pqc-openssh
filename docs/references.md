# Technical references and version context

Checked 2026-12-18. These references support background and mechanism; they are not substitutes for the recorded experimental evidence.

| ID | Primary source | Relevance |
|---|---|---|
| R1 | [FreeBSD 15.2 release announcement](https://www.freebsd.org/releases/15.2R/announce/) | Release date 2026-12-15; OpenSSH 10.6p2 and hybrid host-key generation. |
| R2 | [FreeBSD 15.2 release notes, Contributed Software](https://www.freebsd.org/releases/15.2R/relnotes/#userland-contrib) | OpenSSH 10.6p2; startup generation of PQ host keys (src commit fc00d6b60eee); OpenSSL 3.5.9. |
| R3 | [OpenSSH 10.4 release notes, New features](https://www.openssh.org/txt/release-10.4) | Introduction of experimental ML-DSA-44/Ed25519 composite signature support, opt-in at that release. |
| R4 | [OpenSSH 10.6 release notes, New features](https://www.openssh.org/txt/release-10.6) | Enables the hybrid signature algorithm; removes previous vendor suffix, with regeneration/removal of experimental keys required. |
| R5 | [ssh_config(5), HostKeyAlgorithms](https://man.openbsd.org/ssh_config#HostKeyAlgorithms) | Known host-key algorithms can be preferred over the original default order. |
| R6 | [ssh_config(5), UpdateHostKeys](https://man.openbsd.org/ssh_config#UpdateHostKeys) | Learning additional keys after authentication, constraints on trust source and default behavior when using a custom file. |
| R7 | [OpenSSH post-quantum cryptography](https://www.openssh.org/pq.html) | Distinguishes retrospective confidentiality risk from future real-time signature forgery; hybrid KEX default since 9.0, ML-KEM KEX default since 10.0. Use release-specific notes for signature support rather than older general FAQ wording. |
| R8 | [RFC 4253, section 7.1](https://www.rfc-editor.org/rfc/rfc4253#section-7.1) and [section 7.3](https://www.rfc-editor.org/rfc/rfc4253#section-7.3) | Algorithm selection and activation of transport keys. |
| R9 | [RFC 4252](https://www.rfc-editor.org/rfc/rfc4252) | User authentication is separate from the transport. |
| R10 | [RFC 10042](https://www.rfc-editor.org/rfc/rfc10042.html) | SSH hybrid ML-KEM key exchange and threat context. |
| R11 | [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final); [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | ML-KEM and ML-DSA primitives; not a certification of this SSH implementation. |
| R12 | [FreeBSD status report process](https://docs.freebsd.org/en/articles/freebsd-status-report-process/) | Reporting format and process. |

**Version distinction:** The 10.4 release notes do not describe the default policy of 10.6. The latter enabled `ssh-mldsa44-ed25519` and changed the earlier experimental identifier. The tested release is 10.6p2, not 10.4. Enabling an algorithm is not equivalent to ranking it first or negotiating it in a particular connection. The local configuration dump and exact wire negotiation labels are the relevant evidence. No claim is made here about the final standardization status of the composite-signature specification, or about the compatibility of keys created with the experimental implementation.

The exact installed client manual and binary/source identifiers should be captured during confirmation; the online manual can evolve.
