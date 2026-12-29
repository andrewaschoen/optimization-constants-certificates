set -eu
shasum -a 256 * > "$MINI_RESULTS_DIR/inputs.sha256"
for x in A1 tuned; do
/opt/homebrew/bin/python3 -Bs cone.py "$x.txt" "$x.json" > "$MINI_RESULTS_DIR/$x"
cat "$MINI_RESULTS_DIR/$x"
done
