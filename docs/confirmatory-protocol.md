# Confirmatory protocol — DRAFT revision 2 (2026-12-18)

Not frozen, not anchored, not executed. All seven prior runs are exploratory. The proposed sample size and controls are design choices subject to reviewer approval, not results or statistical power claims.

## Question and scope

For independently provisioned reference-matched FreeBSD 15.2 / OpenSSH 10.6p2 client and server environments with classical and composite host keys offered, does changing only the experimental trust file change the negotiated server host signature without changing the KEX? Two distinct environments, one preferably remote (separate client and server). The old Linux client (9.6p1 Ubuntu-3ubuntu13.18) is a separate interoperability endpoint, not a replication of the primary comparison. Other versions are exploratory until separately frozen. Exact labels, no alias normalization.

## Conditions and predictions

| Condition | Trust | Client algorithm settings | Expected host signature | Expected KEX |
|---|---|---|---|---|
| A | Hybrid only | Default (no explicit algorithm flags) | `ssh-mldsa44-ed25519` | `mlkem768x25519-sha256` |
| B | Ed25519 only | Default | `ssh-ed25519` | `mlkem768x25519-sha256` |
| C | All offered plain keys | Default | `ssh-ed25519` | `mlkem768x25519-sha256` |
| P | Hybrid only | Force both expected algorithms | `ssh-mldsa44-ed25519` | `mlkem768x25519-sha256` |
| L (separate endpoint) | Ed25519 only | Linux 9.6p1 default | `ssh-ed25519` | `sntrup761x25519-sha512@openssh.com` |

Predictions are conditional on matched reference builds, effective configured policies and identical server offer sets within each primary environment. All are expected to verify the pinned host key, exchange NEWKEYS and then reject user authentication. Condition L has its own compatibility prerequisites and is not counted in the primary endpoint.

## Design and recording

In each of two independently provisioned reference environments, run three A–B–A and three B–A–B blocks (18 primary connections per environment, 36 total); one C and one P control per environment (four additional connections). Before collecting data, record a random seed, generate and save the block schedule, and freeze/anchor the protocol, manifests, eligibility criteria and capture/verifier versions. Record optional L separately. Fix the endpoint, server offer inventory, client and server executable identity, effective settings and trust snapshots. Only the trust snapshot changes within a primary block. Use fresh SSH processes and new private log directories, no connection sharing. Disable trust updates, global trust sources, normal credential attempts and DNS trust. Require strict host checking and independently verified public keys. Schedule safe intervals before testing to avoid server authentication penalties; stop and record unexpected rate limits without silently retrying. Use an isolated lab, never alter production authentication.

Record environment metadata as specified in [environment.md](environment.md), trust hashes, exact command and UTC timestamps, client and server KEXINIT offers, `order_hostkeyalgs` if available, selected KEX and host signature, verified fingerprints, NEWKEYS in both directions, user authentication outcome, exit code and any errors. Use the same criteria for every run. Archive all raw logs privately, including failures, and review any public redactions.

## Decision rules

Unit: complete scheduled primary block. PASS only if every connection matches the specified KEX and host signature, validates its pinned key, sends and receives exactly one NEWKEYS in the correct order and reaches the expected user-authentication rejection. The expected SSH exit is nonzero (normally 255); exit code alone is not evidence. Check raw logs, not only selected lines. A completed transport under unchanged eligible conditions that selects an unexpected KEX or host signature contradicts the corresponding prediction (FALSIFIED for that prediction/environment). An eligible run selecting an unexpected algorithm before host validation fails is also evidence against the selection prediction if both offers and the actual selection are established; separately record failed transport. Missing data, environmental failure, mismatched versions or policy, unexplained changed offer sets, and deviations from the frozen design are INCONCLUSIVE for the affected claim; preserve them and do not substitute runs silently. An unexpected successful login invalidates the intended pre-authentication isolation and must be reported as a deviation, not a PASS.

Report outcomes per condition and block, the controls, the number scheduled/completed/contradictory/inconclusive, and all deviations. Do not claim overall confirmation unless every primary block and the two controls in each environment pass; report any partial support separately. Independent human replication requires evidence from a separate investigator, not merely a second machine. No population inference or statistical significance claim is planned.

Automatic trust migration is excluded from this endpoint; see the distinct [UpdateHostKeys protocol](updatehostkeys-protocol.md).
