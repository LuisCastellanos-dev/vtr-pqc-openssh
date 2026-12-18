#!/usr/bin/env python3
"""Capture one authorized SSH lab connection into a fresh private directory."""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
from datetime import datetime, timezone

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('host','user','trust','out'): p.add_argument('--'+name,required=True)
    p.add_argument('--port',type=int,default=22);p.add_argument('--kex');p.add_argument('--hostkey')
    a=p.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_.:-]+',a.host) or a.host.startswith('-') or not re.fullmatch(r'[A-Za-z0-9_.-]+',a.user) or a.user.startswith('-') or not 1<=a.port<=65535:
        p.error('invalid lab endpoint')
    for value in (a.kex,a.hostkey):
        if value and not re.fullmatch(r'[A-Za-z0-9@._-]+',value): p.error('single algorithm name required')
    trust=Path(a.trust).resolve(strict=True)
    if not trust.is_file(): p.error('trust must be a verified regular file')
    out=Path(a.out).resolve(); repo=Path(__file__).resolve().parents[1]
    if out==repo or repo in out.parents: p.error('capture outside public repository')
    os.umask(0o077);out.mkdir(mode=0o700,parents=False,exist_ok=False)
    snapshot=out/'trust.snapshot';snapshot.write_bytes(trust.read_bytes())
    if not snapshot.stat().st_size: p.error('empty trust snapshot')
    for name,args in [('openssh',['ssh','-V']),('kex',['ssh','-Q','kex']),('keys',['ssh','-Q','key']),('uname',['uname','-a'])]:
        r=subprocess.run(args,capture_output=True,check=True,timeout=15)
        (out/(name+'.txt')).write_bytes(r.stdout+r.stderr)
    cmd=['ssh','-vvv','-F','/dev/null','-E',str(out/'handshake.log'),'-p',str(a.port),'-o','UserKnownHostsFile='+str(snapshot),'-o','GlobalKnownHostsFile=/dev/null','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','PreferredAuthentications=none','-o','BatchMode=yes','-o','ConnectTimeout=10','-o','IdentityAgent=none','-o','ClearAllForwardings=yes','-o','RequestTTY=no']
    if a.kex: cmd+=['-o','KexAlgorithms='+a.kex]
    if a.hostkey: cmd+=['-o','HostKeyAlgorithms='+a.hostkey]
    cmd+=['-l',a.user,a.host,'true']
    meta={'argv':cmd,'started_utc':datetime.now(timezone.utc).isoformat()}
    try:
        r=subprocess.run(cmd,capture_output=True,timeout=30)
        meta.update(status='completed',exit_code=r.returncode)
        (out/'stdout.txt').write_bytes(r.stdout);(out/'stderr.txt').write_bytes(r.stderr)
    except subprocess.TimeoutExpired as e:
        meta.update(status='timeout',exit_code='not_available')
        (out/'stdout.txt').write_bytes(e.stdout or b'');(out/'stderr.txt').write_bytes(e.stderr or b'')
    meta['ended_utc']=datetime.now(timezone.utc).isoformat()
    (out/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
    (out/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n' for f in sorted(out.iterdir()) if f.is_file() and f.name!='SHA256SUMS'))
    print(f"Capture {meta['status']}, SSH exit={meta['exit_code']}; inspect private log. Capture is not a PASS verdict.")
    return 0 if meta['status']=='completed' else 1

if __name__=='__main__': sys.exit(main())
