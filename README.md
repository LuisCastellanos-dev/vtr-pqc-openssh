# VTR-PQC — Trust-state dependency in OpenSSH

**Exploratory release v0.1.0 · publication candidate · 2026-12-18 · Vector Telemetry Research (VTR)**

Operational post-quantum migration assurance on FreeBSD. This repository distinguishes implemented capabilities, configured policy, client trust state and negotiated transport algorithms. It characterizes documented OpenSSH behavior, not a new vulnerability or a cryptographic proof.

## Observations

A FreeBSD 14.5-RELEASE-p5 to 15.2-RELEASE upgrade added hybrid ML-DSA-44/Ed25519 host-key support to the observed installation. In seven reported exploratory connections, both sides completed NEWKEYS. User authentication was rejected; no authenticated shell or command execution is claimed.

| Run | Client | Trust | Algorithm selection | KEX | Server signature |
|---|---|---|---|---|---|
| 01 | FreeBSD | Hybrid | Forced | ML-KEM/X25519 | Hybrid |
| 02 | FreeBSD | Hybrid | Forced | ML-KEM/X25519 | Hybrid |
| 03 | FreeBSD | All available | Default | ML-KEM/X25519 | Ed25519 |
| 04 | FreeBSD | Hybrid | Default | ML-KEM/X25519 | Hybrid |
| 05 | FreeBSD | Classical | Default | ML-KEM/X25519 | Ed25519 |
| 06 | FreeBSD | Hybrid | Default | ML-KEM/X25519 | Hybrid |
| 07 | Linux | Classical | Default | SNTRUP761/X25519 | Ed25519 |

Hybrid signature means `ssh-mldsa44-ed25519`. Runs 04–06 form an A–B–A sequence on one machine. Run 07 is a separate interoperability observation, not an independent reproduction of the A–B–A sequence.

## Version and threat context

Runs 01–06: FreeBSD 15.2-RELEASE, OpenSSH 10.6p2, OpenSSL 3.5.9. Run 07 client: `OpenSSH_9.6p1 Ubuntu-3ubuntu13.18`, OpenSSL 3.0.13. The server wire banner reported OpenSSH 10.6 with the FreeBSD version addendum; the daemon patch level is based on installed release metadata, not a separately attested server binary. See [exact environment and labels](docs/environment.md) and [expected.tsv](evidence/expected.tsv).

OpenSSH 10.4 initially introduced the composite signature as experimental and opt-in; 10.6 enabled the unsuffixed algorithm. FreeBSD 15.2 generates corresponding host keys on startup. See [official version references](docs/references.md). Selection is still influenced by the known host keys, as specified in [HostKeyAlgorithms](https://man.openbsd.org/ssh_config#HostKeyAlgorithms).

All seven observed transports used hybrid KEX intended to address harvest-now/decrypt-later threats. Classical host signatures do not by themselves negate that retrospective confidentiality protection; they remain a concern for future active impersonation. These are threat-model distinctions, not a cryptographic security proof. User authentication remains separate.

## Verify the published excerpts (offline)

Requires Python 3.9+; no third-party dependencies or network access.

```sh
python3 tools/verify.py
python3 -m unittest discover -s tests -v
```

The verifier checks the public evidence hashes, exact algorithm labels, single NEWKEYS send/receive, their ordering and expected authentication rejection. It checks the match line where supplied. It does not verify SSH signatures, reconstruct omitted records, or establish authenticity of the original logs.

## Reproduce on an authorized lab

See [reproduction guide](docs/reproduction.md) and [draft confirmatory protocol](docs/confirmatory-protocol.md). Capture into a fresh private directory using `tools/capture.py`. Never copy a private key, real known_hosts file, SSH credentials or unreviewed debug logs into this repository.

## Evidence status

See [provenance](docs/provenance.md), [results and limitations](docs/analysis.md), and [publication gate](docs/release-checklist.md). The supplied files are redacted terminal excerpts, not original full logs. The operator reported matching local checksums for all 16 original FreeBSD artifacts and seven original Linux artifacts, with exactly one NEWKEYS reception in each of the seven original handshake logs. These checks were performed on the source systems; the public verifier does not inspect the private originals. A separate unprivileged FreeBSD capture-tool smoke test completed transport negotiation and passed all nine artifact checksum checks. No independent replication or external timestamp is claimed.

## Next research phase

The [confirmatory protocol](docs/confirmatory-protocol.md) defines reference builds, controls, predicted labels and falsification/inconclusive criteria. It must be frozen and anchored before new data collection. Evaluate the existing [UpdateHostKeys mechanism](docs/updatehostkeys-protocol.md) separately, with successful lab user authentication; learning a new key is not equivalent to selecting it.

## References

See [primary technical references](docs/references.md).

## Licensing

Copyright © 2026 Luis Fidel Castellanos Diaz (Vector Telemetry Research). Original code and tests are licensed under [BSD-2-Clause](LICENSE). Original documentation and the authors’ own contributions to the released evidence are licensed under [CC BY 4.0](LICENSE-DOCUMENTATION.md). Third-party material, including OpenSSH diagnostic excerpts, retains any applicable upstream rights; see the scope notice. No endorsement by FreeBSD or OpenSSH is implied.

Publication candidate; see [publication gate](docs/release-checklist.md).
