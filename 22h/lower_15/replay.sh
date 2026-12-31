#!/bin/sh
set -eu
# Run from the directory of this file. Only Python's standard library is used.
python3 -IB -c 'import sys; assert sys.version_info >= (3,8); print("Python assertions enabled")'
(cd pre && python3 -B extra.py && python3 -B outer.py)
(cd three && python3 -IB three.py && python3 -IB review.py)
(cd four && python3 -IB sphere.py && python3 -IB replay.py && python3 -B guard.py)
(cd nine && python3 -IB nine.py && python3 -IB review.py)
(cd ten && python3 -B qa.py && python3 -IB high.py && python3 -B low.py)
echo 'All Python checks passed'
