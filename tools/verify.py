#!/usr/bin/env python3
"""Verify public excerpt consistency, not cryptographic authenticity."""
import csv
import hashlib
from pathlib import Path
import re
import sys
ROOT = Path(__file__).resolve().parents[1]

def check(text, kex, hostkey, match_visible):
    lines = text.splitlines()
    checks = [f'debug1: kex: algorithm: {kex}',
              f'debug1: kex: host key algorithm: {hostkey}',
              'debug1: SSH2_MSG_NEWKEYS sent', 'debug1: SSH2_MSG_NEWKEYS received']
    for prefix, exact in zip(('debug1: kex: algorithm:', 'debug1: kex: host key algorithm:'), checks[:2]):
        if [s for s in lines if s.startswith(prefix)] != [exact]:
            raise ValueError(f'unexpected or repeated {prefix}')
    for exact in checks[2:]:
        if lines.count(exact) != 1:
            raise ValueError(f'missing or repeated {exact}')
    denials = [i for i,s in enumerate(lines) if 'Permission denied (' in s]
    if len(denials) != 1 or not lines.index(checks[0]) < lines.index(checks[1]) < lines.index(checks[2]) < lines.index(checks[3]) < denials[0]:
        raise ValueError('unexpected event ordering or denial count')
    if any('Host key verification failed' in s or 'REMOTE HOST IDENTIFICATION HAS CHANGED' in s or s.startswith('Authenticated to ') for s in lines):
        raise ValueError('unexpected authentication/host-key event')
    matches = [i for i,s in enumerate(lines) if 'is known and matches the ' in s]
    if match_visible == 'yes':
        label = 'MLDSA44-ED25519' if hostkey == 'ssh-mldsa44-ed25519' else 'ED25519'
        keys = [s for s in lines if s.startswith('debug1: Server host key:')]
        if len(keys) != 1 or not keys[0].startswith(f'debug1: Server host key: {hostkey} SHA256:'):
            raise ValueError('server key mismatch or missing')
        if len(matches) != 1 or f'matches the {label} host key.' not in lines[matches[0]] or not lines.index(checks[1]) < matches[0] < lines.index(checks[2]):
            raise ValueError('missing or inconsistent host match')
    elif match_visible != 'not_shown' or matches:
        raise ValueError('unexpected match visibility')

def main():
    rows = list(csv.DictReader((ROOT/'evidence/expected.tsv').open(), delimiter='\t'))
    ids = [f'run{i:02}' for i in range(1,8)]
    if [r['run'] for r in rows] != ids:
        raise ValueError('expected exactly seven ordered run IDs')
    paths = {'evidence/expected.tsv', *(f'evidence/excerpts/{r}.txt' for r in ids)}
    manifest = {}
    for line in (ROOT/'evidence/SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if name not in paths or name in manifest or not re.fullmatch('[0-9a-f]{64}',digest):
            raise ValueError('invalid manifest entry')
        manifest[name] = digest
    if set(manifest) != paths:
        raise ValueError('manifest coverage mismatch')
    for name, digest in manifest.items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'hash mismatch: {name}')
    for row in rows:
        check((ROOT/f"evidence/excerpts/{row['run']}.txt").read_text(),row['kex'],row['hostkey'],row['match_visible'])
        print(f"{row['run']}: PASS (excerpt consistency; match={row['match_visible']})")
    print('7/7 excerpt checks PASS; 8/8 public hashes PASS. No live SSH or original-log verification performed.')

if __name__ == '__main__':
    try: main()
    except (ValueError, OSError, KeyError) as e:
        print(f'FAIL: {e}',file=sys.stderr);sys.exit(1)
