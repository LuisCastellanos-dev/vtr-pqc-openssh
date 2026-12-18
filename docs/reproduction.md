# Reproduction guide

Use an authorized lab account and server, preferably isolated from production. Keep an existing administrative connection available. No change to the daemon configuration or normal trust store is required. Ensure the lab server already has classical and hybrid host keys configured and offered. Use a client whose `ssh -Q key` contains `ssh-mldsa44-ed25519` and `ssh -Q kex` contains `mlkem768x25519-sha256`. A client lacking them is an interoperability control, not a failure of the hybrid test.

On the client, create a private directory outside the repository. Obtain **public** server keys through a trusted administrative channel, verify fingerprints independently, and create three known_hosts files with the actual target hostname/address and key type/blob: hybrid only, Ed25519 only, all offered host public keys. For port 22 use the host/address as first field; for a nonstandard port use `[host]:port`. Never trust ssh-keyscan output without independent verification. Keep the files unchanged during a sequence. Do not use real user trust files.

Example on the server itself for loopback, using a regular lab user and readable public key files:

```sh
umask 077
mkdir -p "$HOME/pqc-private"
cd "$HOME/pqc-private"
awk '{print "127.0.0.1", $1, $2}' /etc/ssh/ssh_host_mldsa44_ed25519_key.pub > hybrid
awk '{print "127.0.0.1", $1, $2}' /etc/ssh/ssh_host_ed25519_key.pub > classical
awk '{print "127.0.0.1", $1, $2}' /etc/ssh/ssh_host_*_key.pub > all
```

Check `ssh-keygen -lf hybrid`, `ssh-keygen -lf classical`, and `ssh-keygen -lf all` against trusted fingerprints. For remote tests construct equivalent files with the remote host/address. With the repository path substituted below, and LABUSER replaced with an existing authorized user:

```sh
python3 /path/to/repo/tools/capture.py --host 127.0.0.1 --user LABUSER --trust hybrid --out forced --kex mlkem768x25519-sha256 --hostkey ssh-mldsa44-ed25519
python3 /path/to/repo/tools/capture.py --host 127.0.0.1 --user LABUSER --trust all --out all-01
python3 /path/to/repo/tools/capture.py --host 127.0.0.1 --user LABUSER --trust hybrid --out a-01
python3 /path/to/repo/tools/capture.py --host 127.0.0.1 --user LABUSER --trust classical --out b-01
python3 /path/to/repo/tools/capture.py --host 127.0.0.1 --user LABUSER --trust hybrid --out a-02
```

The capture tool disables credential methods and trust updates, pins verified keys, and refuses to reuse an output directory. It runs one SSH connection per invocation, records client capabilities, command, exit status and hashes. It intentionally requests `true`; no successful authentication is expected. Inspect the exit status and debug log: exit 255 alone is not a PASS. Require correct negotiated algorithms, server host-key match, one NEWKEYS sent and received and permission denied after NEWKEYS. If a host-key mismatch, timeout, unavailable algorithm, or server penalty occurs, record it; do not disable verification. Avoid rapid repeated authentication failures; respect server rate limits. Capture server `sshd -T` (with appropriate Match context if applicable), version and host-key fingerprints separately via an administrative channel; keep those private.

The script is a new reproduction tool, not the original run01–07 command history. It passed one unprivileged loopback smoke test on the research FreeBSD 15.2 server with Python 3.12; the operator verified nine generated artifact hashes and one NEWKEYS reception. This is a tool validation, not independent replication. No credentials are needed. Share only reviewed redacted excerpts and the outcome matrix; preserve complete logs privately.

For the confirmatory phase, follow the [frozen-protocol gate](confirmatory-protocol.md) and capture the additional [version and server metadata](environment.md). Do not enable UpdateHostKeys in the transport-only capture tool; the [separate future protocol](updatehostkeys-protocol.md) requires successful user authentication and writable disposable trust stores.
