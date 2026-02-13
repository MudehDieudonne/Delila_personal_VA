#!/usr/bin/env python3

import argparse
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.identity import IdentityManager


def main():
    parser = argparse.ArgumentParser(description="Enroll King identity (voice and/or face).")
    parser.add_argument("--voice", help="Path to WAV file for voice enrollment.")
    parser.add_argument("--face", help="Path to image file for face enrollment.")
    args = parser.parse_args()

    if not args.voice and not args.face:
        parser.error("Provide at least one of --voice or --face")

    identity = IdentityManager()

    if args.voice:
        ok, msg = identity.enroll_voice(args.voice)
        print(("OK" if ok else "FAIL") + f" | voice | {msg}")

    if args.face:
        ok, msg = identity.enroll_face(args.face)
        print(("OK" if ok else "FAIL") + f" | face | {msg}")


if __name__ == "__main__":
    main()
