#!/bin/bash

# Loop through only labs 1-7
for dir in lab1 lab2 lab3 lab4 lab5 lab6 lab7 ; do
    [ -d "$dir" ] || continue

    # Loop through PNG files that start with "exercise"
    for pngfile in "$dir"/exercise*.png ; do
        [ -f "$pngfile" ] || continue

        echo "Inverting colors: $pngfile"

        # Invert colors using ImageMagick convert command
        convert "$pngfile" -negate "$pngfile"

    done
done

echo "Color inversion complete!"
