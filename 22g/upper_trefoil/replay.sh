#!/bin/sh
set -eu
cd "$(dirname "$0")"
nice -n 19 python3 -I -B -O verify_stage2.py
exec nice -n 19 python3 -I -B -O check_sweep.py
