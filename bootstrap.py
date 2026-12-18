#!/usr/bin/env python3
"""Cold Fold · HYDROGENESIS bootstrap.

Verifies every file in this release against SHA256SUMS.txt, checks the
seal's master hash, unpacks the frozen preregistration package into
./unpacked/ and verifies it against its own hash list, then prints status.

Usage:  python bootstrap.py            # verify + unpack + status
        python bootstrap.py --verify   # verify only, no unpacking
Exit code 0 = sealed and intact; 1 = a mismatch or a missing file.
Standard library only (Python 3.8+); runs on Windows, macOS, Linux, iOS (Pythonista/a-Shell).
"""
import hashlib, os, sys, zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join("frozen", "Prereg_Freeze_2026-12-18.zip")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_sums(path):
    sums = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.strip():
                digest, name = line.split("  ", 1)
                name = name[2:] if name.startswith("./") else name
                sums[name.replace("/", os.sep)] = digest
    return sums


def verify(base, sums_file):
    bad = 0
    for name, digest in sorted(read_sums(os.path.join(base, sums_file)).items()):
        p = os.path.join(base, name)
        if not os.path.exists(p):
            print(f"  MISSING  {name}"); bad += 1
        elif sha256(p) != digest:
            print(f"  FAIL     {name}"); bad += 1
    return bad


def seal_master():
    for line in open(os.path.join(ROOT, "HYDROGENESIS_SEAL.md"), encoding="utf-8"):
        if line.startswith("Master hash:"):
            return line.split("`")[1]
    return None


def main():
    os.chdir(ROOT)
    print("⟐ Cold Fold · HYDROGENESIS bootstrap")
    bad = verify(ROOT, "SHA256SUMS.txt")
    print(f"  release files: {'OK' if not bad else f'{bad} problem(s)'}")
    master = sha256(os.path.join(ROOT, "SHA256SUMS.txt"))
    sealed = seal_master()
    seal_ok = master == sealed
    print(f"  seal master hash: {'OK' if seal_ok else 'MISMATCH'}  {master}")
    bad += 0 if seal_ok else 1
    if "--verify" not in sys.argv:
        out = os.path.join(ROOT, "unpacked")
        with zipfile.ZipFile(FROZEN) as z:
            z.extractall(out)
        inner = os.path.join(out, "Prereg_Freeze_2026-12-18")
        ib = verify(inner, "SHA256SUMS.txt")
        print(f"  frozen package unpacked to ./unpacked: {'OK' if not ib else f'{ib} problem(s)'}")
        bad += ib
    print("  status: FROZEN · SEALED · NOT SUBMITTED (OSF waits on the pipeline commit hash, B07)")
    print("ONE · HYDROGENESIS" if not bad else "BROKEN SEAL: do not use this copy")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
