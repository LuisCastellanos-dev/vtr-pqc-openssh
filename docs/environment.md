# Reference environment — exploratory records

Date: 2026-12-18. Both physical machines were operated by the same investigator. Versions below are operator-reported local outputs or explicitly attributed release metadata; they are not independent build attestations.

| Role | Platform | OpenSSH | OpenSSL | Runs |
|---|---|---|---|---|
| Client A | FreeBSD 15.2-RELEASE amd64 | 10.6p2 (`ssh -V`) | 3.5.9 | 01–06 |
| Server | Same FreeBSD installation | Release/base version 10.6p2; observed wire banner `SSH-2.0-OpenSSH_10.6 FreeBSD-20261110` (run07 keyscan) | Base release 3.5.9 | 01–07 |
| Client B | Linux, Ubuntu-packaged OpenSSH | `OpenSSH_9.6p1 Ubuntu-3ubuntu13.18` | `OpenSSL 3.0.13 30 Jan 2024` | 07 |

Server patch level is supported by release metadata and the reported installed suite; a separate server executable version/hash and running process identity have not been independently captured in the published excerpts. The wire banner omits the portable patch level. Linux OS release details, exact binary hashes and full original configuration snapshots are not published here; capture them for confirmation rather than assuming them from the package label.

Pre-upgrade baseline: FreeBSD 14.5-RELEASE-p5. Client capabilities were recorded before and after the upgrade; no pre-upgrade negotiation experiment was performed. The upgrade added a listed `mlkem768nistp256-sha256` client capability, absent from the reported effective server KEX list, and the new `ssh-mldsa44-ed25519` and `ssh-mldsa44-ed25519-cert` key types. The effective server host-key algorithm list permitted the composite signature and listed its host key. The original transcript is held privately.

The exact negotiated identifiers for each run are in [expected.tsv](../evidence/expected.tsv) and the public excerpts. In particular, Run 07 used `sntrup761x25519-sha512@openssh.com`, not the unsuffixed alias. The FreeBSD runs used `mlkem768x25519-sha256`. No alias normalization is performed by the verifier.

Reference: [official release notes](references.md) (R1–R4), [provenance](provenance.md). Capture full client `ssh -V`, server `sshd -V` (or build/version evidence if unavailable), running executable identity, `ssh -Q HostKeyAlgorithms`, `ssh -Q kex`, `ssh -G` with actual test options, server `sshd -T -C` with correct connection context if needed, `uname -a`, OS release and OpenSSL metadata during confirmation. Effective configuration is not a substitute for the actual KEXINIT offers.
