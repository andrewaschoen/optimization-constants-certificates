#!/bin/sh
# Run here, with the original Tiruviluamala verifier as the only argument.
set -eu
test "$#" -eq 1
shasum -a 256 -c SHA256SUMS
printf '067f16311ec87699c6cf3afd848f3a6b3e981df7a1fc179ec5e7f95df16d6226  %s\n' "$1" | shasum -a 256 -c -
python3 -IBOS -u "$1" witness.json
python3 -IBS -u verify_102f_grok.py witness.json --negative-controls
python3 -IBOS -u gram.py
python3 -IBOS -u tail.py
python3 -IBOS -u controls.py
python3 -IBOS -u verify_profile_grok.py witness.json --negative-controls
python3 -IBOS -u compact.py
python3 -IBOS -u ordered.py witness.json
python3 -IBOS -u arithmetic.py
