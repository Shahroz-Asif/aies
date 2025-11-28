#!/bin/bash

# Loop through all directories in the current directory
for dir in */ ; do
    [ -d "$dir" ] || continue

    # Loop through all Python files in the directory
    for pyfile in "$dir"/*.py ; do
        [ -f "$pyfile" ] || continue

        # Extract filename without extension
        base=$(basename "$pyfile" .py)

        # Output screenshot path
        outfile="$dir/${base}.png"

        echo "Processing $pyfile → $outfile"

        # Run with termshot (command is inside quotes)
        termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
            -f "$outfile" \
            "python3 \"$pyfile\""

        # Invert colors using ImageMagick
        magick "$outfile" -negate "$outfile"

    done
done
