#!/bin/bash

echo "=== Compiling Flex Programs for Lab 11 ==="

cd lab11

for file in exercise*.l; do
    base=$(basename "$file" .l)
    echo "Compiling $file..."
    flex "$file"
    gcc lex.yy.c -o "$base" -lfl 2>/dev/null || gcc lex.yy.c -o "$base" -ll
    if [ $? -eq 0 ]; then
        echo "✓ Created executable: $base"
    else
        echo "✗ Failed to compile $file"
    fi
    rm -f lex.yy.c
done

echo ""
echo "=== Compiling Flex Programs for Lab 12 ==="

cd ../lab12

for file in exercise*.l; do
    base=$(basename "$file" .l)
    echo "Compiling $file..."
    flex "$file"
    gcc lex.yy.c -o "$base" -lfl 2>/dev/null || gcc lex.yy.c -o "$base" -ll
    if [ $? -eq 0 ]; then
        echo "✓ Created executable: $base"
    else
        echo "✗ Failed to compile $file"
    fi
    rm -f lex.yy.c
done

cd ..

echo ""
echo "=== Compilation Complete ==="
echo ""
echo "Usage:"
echo "  cd lab11 && ./exercise1_count_tokens < input.txt"
echo "  cd lab12 && ./exercise2_weather_chatbot"
