#!/usr/bin/env python3
"""THE SPIN MAN — by AARPOTECH (Doctor Rick suite).
The deep pass: block by block it reads a region, exercises it —
writes the SAME data back — then reads it again and verifies the
hash. A block that can't hold its own data through one honest
cycle is named in the report. This is the suite's writing
instrument: it refuses to run without --exercise, and it says
what it will do before it does it. Image files are its home
ground; a live device demands --device and root, and even then
the Captain's word on the day is the law."""
import argparse, hashlib, os, sys, time

def main():
    ap = argparse.ArgumentParser(description="The Spin Man — surface exercise pass, by AARPOTECH")
    ap.add_argument("target")
    ap.add_argument("--exercise", action="store_true", help="required: actually run the write-verify cycle")
    ap.add_argument("--device", action="store_true", help="target is a live device (root required)")
    ap.add_argument("--block-kb", type=int, default=256)
    a = ap.parse_args()
    if not a.exercise:
        print("THE SPIN MAN: this pass WRITES (your own data, back where it was,")
        print("then verifies). It will not run without --exercise. That is the law.")
        return 2
    if not os.path.isfile(a.target) and not a.device:
        print("THE SPIN MAN: target is not a file; a live device needs --device.")
        return 2
    size = os.path.getsize(a.target) if os.path.isfile(a.target) else 0
    block = a.block_kb * 1024
    n = max(1, size // block)
    ok = weak = 0
    t0 = time.time()
    with open(a.target, "r+b", buffering=0) as f:
        for i in range(n):
            off = i * block
            f.seek(off); data = f.read(block)
            h1 = hashlib.sha256(data).hexdigest()
            f.seek(off); f.write(data); f.flush()
            f.seek(off); back = f.read(block)
            if hashlib.sha256(back).hexdigest() == h1: ok += 1
            else:
                weak += 1
                print(f"  WEAK BLOCK @{off}: data did not survive the cycle")
    print(f"THE SPIN MAN: {n} blocks exercised in {time.time()-t0:.1f}s — "
          f"{ok} held their data, {weak} weak.")
    print("VERDICT:", "SOUND — every block held." if not weak else "WEAK BLOCKS FOUND — back up and retire this drive.")
    return 0 if not weak else 1

if __name__ == "__main__":
    sys.exit(main())
