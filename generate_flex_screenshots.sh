#!/bin/bash

echo "=== Generating Screenshots for Flex Programs (Labs 11-12) ==="

# Lab 11 - Flex programs
echo "Processing Lab 11..."
cd lab11
for exe in exercise1_count_tokens exercise2_comment_support exercise3_symbol_table ; do
    if [ ! -f "$exe" ]; then
        echo "  ✗ $exe not found - run ./compile_flex.sh first"
        continue
    fi
    
    outfile="${exe}.png"
    echo "  $exe < sample_input.txt → $outfile"
    termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
        -f "$outfile" \
        "./$exe < sample_input.txt"
    convert "$outfile" -negate "$outfile"
done
cd ..

# Lab 12 - Flex programs
echo "Processing Lab 12..."
cd lab12
for exe in exercise1_numbers_dates exercise2_weather_chatbot exercise3_case_insensitive ; do
    if [ ! -f "$exe" ]; then
        echo "  ✗ $exe not found - run ./compile_flex.sh first"
        continue
    fi
    
    outfile="${exe}.png"
    echo "  $exe < sample_input.txt → $outfile"
    
    # Special handling for chatbot - needs interactive input
    if [ "$exe" = "exercise2_weather_chatbot" ]; then
        echo -e "What's the weather like?\nbye" | termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
            -f "$outfile" \
            "./$exe"
    else
        termshot -c --no-decoration --no-shadow --clip-canvas -C 120 \
            -f "$outfile" \
            "./$exe < sample_input.txt"
    fi
    
    convert "$outfile" -negate "$outfile"
done
cd ..

echo ""
echo "=== Flex Screenshot Generation Complete ==="
