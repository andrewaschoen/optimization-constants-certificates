#!/bin/sh
set -eu
cd "$(dirname "$0")"
nice -n 19 python3 -IB verify_111a_k58.py
