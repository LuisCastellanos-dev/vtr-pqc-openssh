# Future research — UpdateHostKeys (DRAFT, NOT_EVALUATED)

Do not execute until the isolated lab and protocol are reviewed. This is a separate experiment, not a new result from the seven exploratory runs.

## Question

Can a compatible client with initially Ed25519-only trust learn the server's composite host key through the existing OpenSSH `UpdateHostKeys` mechanism after successful user authentication? If learned, does the next fresh connection actually select the composite signature while the old Ed25519 key remains trusted? Learning and selection are separate endpoints. No custom migration mechanism is proposed.

## Reference and prerequisites

Use FreeBSD 15.2-RELEASE with OpenSSH 10.6p2 on both sides for the primary test. Use an isolated authorized lab server offering both verified keys, dedicated nonprivileged account and disposable authentication credential. Never copy production private keys or alter the operator's real known_hosts. Use a regular, writable experimental `UserKnownHostsFile` containing only the independently verified Ed25519 host key at baseline; no global trust store, no DNS trust, no certificate authentication of the host, strict host checking, no connection reuse. Since a custom UserKnownHostsFile can disable automatic updating by default, explicitly set the test arm's UpdateHostKeys value. The current capture.py is for unauthenticated transport only and is not sufficient for this experiment.

## Proposed paired controls

Start each arm from a fresh byte-identical copy of the classical-only trust file. Record hash, parsed key types and verified fingerprints. Keep binaries, server key inventory, endpoint, successful user-authentication method and other options fixed. Arm A: `UpdateHostKeys=no`. Arm B: `UpdateHostKeys=yes`. Authenticate using the disposable lab credential and execute only a harmless command such as `true`; require exit 0. Capture private debug output and trust file immediately after disconnect. Check any learned key's fingerprint against the independently obtained server public key and inspect hostkeys extension/proof diagnostics. Then open a fresh connection in each arm with `UpdateHostKeys=no` and no algorithm override; record actual KEX, host signature and trust match. Record whether Ed25519 remains in the store, as well as any other learned or removed keys. Repeat with newly initialized snapshots after freezing repetition count and run order. An old-client run may be added as a separate compatibility control if supported and predeclared; do not conflate unsupported algorithms with failure of key rotation on the compatible build.

## Outcomes

| Endpoint | Prediction / evaluation |
|---|---|
| Learning, no-update arm | No hybrid entry added; trust content unchanged. |
| Learning, update arm | Hybrid public key added and independently matched after successful authentication, conditional on server extension support and acceptance rules. |
| Subsequent selection | Measure separately. If both classical and hybrid keys remain and original preference ordering applies, exploratory prediction is Ed25519 despite learning the hybrid key. Unexpected hybrid selection is evidence against that conditional prediction. |
| Negative or incomplete | No learning despite eligible completed exchange contradicts the learning prediction; absent extension, failed authentication, wrong version, unsupported key, unverified fingerprints or missing logs must be classified explicitly, not reported as confirmed migration. |

Do not remove the classical identity merely to force success. A separately frozen test may evaluate deliberate verified retirement of a classical key, only on disposable trust snapshots. No security proof or recommendation to retire production host keys is inferred from these tests.

Reference: [ssh_config(5), UpdateHostKeys](https://man.openbsd.org/ssh_config#UpdateHostKeys); [HostKeyAlgorithms](https://man.openbsd.org/ssh_config#HostKeyAlgorithms). See [technical references](references.md).
