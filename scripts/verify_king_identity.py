#!/usr/bin/env python3

import argparse
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.identity import IdentityManager


def main():
    parser = argparse.ArgumentParser(description="Verify King identity (voice and/or face).")
    parser.add_argument("--voice", help="Path to WAV file for voice verification.")
    parser.add_argument("--face", help="Path to image file for face verification.")
    args = parser.parse_args()

    if not args.voice and not args.face:
        parser.error("Provide at least one of --voice or --face")

    identity = IdentityManager()

    if args.voice:
        decision = identity.verify_voice(args.voice)
        print(
            f"voice | verified={decision.verified} score={decision.score:.3f} "
            f"threshold={decision.threshold:.3f} reason={decision.reason}"
        )

    if args.face:
        decision = identity.verify_face(args.face)
        print(
            f"face | verified={decision.verified} score={decision.score:.3f} "
            f"threshold={decision.threshold:.3f} reason={decision.reason}"
        )


if __name__ == "__main__":
    main()
