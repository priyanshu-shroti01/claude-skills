"""Check the official inputs before baking a ShrotiHost garment texture."""
import argparse
import hashlib
from pathlib import Path

EXPECTED = {
    "public/logo-on-light.svg": "c5e541e3270c7a41f7b26ab6b3c189cb8efbcf91c405bb1d7e4ed797948f0add",
    "public/logo-on-dark.svg": "2c097b65d2f15d8c19bbc1199d83067e8452b1fddd569977cab8136ea40a4606",
    "src/app/favicon.ico": "399f6eb1adcbc02508b2f63991410df745db2298d2da67fd5dae585261d7e781",
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    for name, expected in EXPECTED.items():
        actual = hashlib.sha256((args.checkout / name).read_bytes()).hexdigest()
        if actual != expected:
            raise SystemExit(f"{name}: unexpected SHA-256 {actual}")
        print(f"{actual}  {name}")
