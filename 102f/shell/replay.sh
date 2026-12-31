#!/bin/sh
# Run in this folder with a pinned copy of the original JSON and base verifier.
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
printf '%s  %s\n' 50376c1ba2b4436ad1d42fd2a1650ce6a513a489c254593e887815519f67cf56 "$1" 067f16311ec87699c6cf3afd848f3a6b3e981df7a1fc179ec5e7f95df16d6226 "$2" | shasum -a 256 -c -
python3 -IB -O -W error "$2" "$1"
python3 -IB -O -W error controls.py "$1"
python3 -IB -O -W error weighted.py "$1"
python3 -IB -O -W error odd_check.py "$1"
