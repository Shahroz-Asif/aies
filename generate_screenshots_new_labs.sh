#!/bin/bash

echo "=== Generating Screenshots for Labs 9-14 ==="

# Lab 9 - Face detection (webcam-based, skip automated screenshots)
echo "Skipping Lab 9 (webcam required - manual screenshots needed)"

# Lab 10 - Frame-based knowledge (Python)
echo "Processing Lab 10..."
for pyfile in lab10/*.py ; do
    [ -f "$pyfile" ] || continue
    base=$(basename "$pyfile" .py)
    outfile="lab10/${base}.png"
    echo "  $pyfile → $outfile"
    termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
        -f "$outfile" \
        "python3 \"$pyfile\""
    convert "$outfile" -negate "$outfile"
done

# Lab 11 - Flex programs (skip, requires flex compiler)
echo "Skipping Lab 11 (Flex programs - compile manually with compile_flex.sh)"

# Lab 12 - Flex programs (skip, requires flex compiler)
echo "Skipping Lab 12 (Flex programs - compile manually with compile_flex.sh)"

# Lab 13 - Decision logic (Python)
echo "Processing Lab 13..."
for pyfile in lab13/*.py ; do
    [ -f "$pyfile" ] || continue
    base=$(basename "$pyfile" .py)
    outfile="lab13/${base}.png"
    echo "  $pyfile → $outfile"
    termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
        -f "$outfile" \
        "python3 \"$pyfile\""
    convert "$outfile" -negate "$outfile"
done

# Lab 14 - Real-time ML (webcam-based, skip automated screenshots except deployment guide)
echo "Processing Lab 14..."
pyfile="lab14/exercise3_deployment_guide.py"
if [ -f "$pyfile" ]; then
    base=$(basename "$pyfile" .py)
    outfile="lab14/${base}.png"
    echo "  $pyfile → $outfile"
    termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
        -f "$outfile" \
        "python3 \"$pyfile\""
    convert "$outfile" -negate "$outfile"
fi
echo "Skipping Lab 14 exercises 1-2 (webcam required - manual screenshots needed)"

echo ""
echo "=== Screenshot Generation Complete ==="
echo ""
echo "Note: Labs 9, 11, 12, and 14 (exercises 1-2) require special handling."
echo "      Labs 11-12: Compile Flex programs first with ./compile_flex.sh"
echo "      Labs 9, 14: Run manually and take screenshots using your system's screenshot tool."
