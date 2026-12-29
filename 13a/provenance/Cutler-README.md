# A width constraint for direct covers

This archive reproduces the direct-motion area lower bound 0.243725 and the reflected upper bound 0.242785071122305 for the same indexed family. Multiplier_worms.pdf supplies the geometric argument and the limiting statements. The supplementary archive Multiplier_geometry.zip is independent and contains the restrictions at 0.246333 and the local exclusions.

## Verification

Use Python 3.10 or newer with assertions enabled and the zstd command-line utility and GCC supporting signed 128-bit integers. No additional Python packages are needed. Extract Multiplier_trees_A.zip and Multiplier_trees_B.zip into the same directory. Together they contain 111 files under cert, totaling about 693 MiB. Allow about 1 GB of disk for extraction. In the extracted directory, run

    g++ -O3 -std=c++20 -fsanitize=signed-integer-overflow,shift -fno-sanitize-recover=all robust.cpp -o robust
    python3 proof.py 6 > actual
    diff results actual
    python3 refcheck.py list.h patterns.h actual
    python3 broad.py
    python3 parameters.py > repeat.csv
    diff family.csv repeat.csv

The argument 6 controls parallelism. The verifier fails on any rejected tree. The ordering of equal counters in the printed summary and the final decimal places of family.csv may be platform dependent. All proof tests use integer comparisons. A floating square root can suggest an integer length bound in the checker, which verifies that bound by squaring. Read reflection.md for the pentagon and the containment proof.

## Tree format

The rows of grid give a key, a primary cup, a signed zigzag, lower and upper endpoints for 64 times the segment angle, lower and upper endpoints for 64 times its horizontal midpoint, the threshold in billionths, and a flag for an initial 90 degree turn of the primary cup. Model numbers index shapes in list.h starting at zero. Type 1 and 4 use angular parameters. Types 6, 7 and 8 refer to arrays in patterns.h. Negative indices negate all model y coordinates. Other stored candidates may be unused. The two-integer lines in results list the model numbers and total insertion counts including primaries, combined over signs. The checker diagnostic called chiral counts types 4, 7 and 8 without testing for accidental symmetries.

Each file named by a key under cert is compressed with zstd. The decompressed content is a preorder tree. Bytes 0 through 14 bisect a pose coordinate with left child first. Byte 254 inserts a signed little-endian 16-bit model, followed by its single subtree. Byte 255 starts a leaf. Each list in a leaf has distinct one-based vertex indices, a zero terminator, and a positive 64-bit little-endian weight in units of 2^-42. One more zero ends the leaf.

Byte 253 starts a contraction record. It holds lists as above without weights, with an extra zero ending the list collection. Each active variable has two following bytes a and b. They propose the normalized range [a/128-1,1-b/128]. One subtree follows. The checker verifies the necessary inequalities at the stated root threshold and checks that all retained coordinates fit before rounding the new center and radius outwards. The minimum printed for terminal leaves does not apply to portions removed by contraction.

## Chord insertions

Byte 252 is followed by two little-endian signed 32-bit integers. Divide both by 2^25 to obtain the half-vector of a required chord. The midpoint is a new translation with a fixed angle. The derivation is in Multiplier_worms.pdf. The rectangle lines of results count terminal boxes, signed lists, model insertions beyond the two primaries, contraction records, inserted chords and the threshold in billionths.

The family has 148 labeled unit paths. The path in broad.py is additional to the segment, triangle and models in family.csv. The first part of broad.py runs on import, checking its length and strict width. Running it as a script also checks the placement after normalization.
