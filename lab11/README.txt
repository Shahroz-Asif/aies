LAB 11 & 12 - FLEX PROGRAMS
============================

These labs use Flex (Fast Lexical Analyzer Generator) to create lexical analyzers
and pattern matchers in C.

COMPILATION
-----------
From the main directory, run:
    ./compile_flex.sh

This will compile all .l files into executables.

Manual compilation (if needed):
    cd lab11
    flex exercise1_count_tokens.l
    gcc lex.yy.c -o exercise1_count_tokens -lfl
    
    (or use -ll if -lfl doesn't work)

RUNNING THE PROGRAMS
--------------------

LAB 11 - Lexical Analysis:

Exercise 1 - Count identifiers and keywords:
    cd lab11
    ./exercise1_count_tokens < sample_input.txt
    
    Or interactively:
    ./exercise1_count_tokens
    (type code, press Ctrl+D to end)

Exercise 2 - Comment support:
    cd lab11
    ./exercise2_comment_support < sample_input.txt

Exercise 3 - Symbol table:
    cd lab11
    ./exercise3_symbol_table < sample_input.txt


LAB 12 - Pattern Matching:

Exercise 1 - Numbers and dates:
    cd lab12
    ./exercise1_numbers_dates
    (type text with numbers and dates, press Ctrl+D)

Exercise 2 - Weather chatbot:
    cd lab12
    ./exercise2_weather_chatbot < sample_input.txt
    
    Or interactively:
    ./exercise2_weather_chatbot
    (type queries, it will respond)

Exercise 3 - Case-insensitive matching:
    cd lab12
    ./exercise3_case_insensitive
    (type "HELLO", "hello", "HeLLo" etc., press Ctrl+D)

SAMPLE INPUT FILES
------------------
- lab11/sample_input.txt: Contains sample C-like code
- lab12/sample_input.txt: Contains weather queries

TROUBLESHOOTING
---------------
- If compilation fails, ensure flex and gcc are installed
- On Ubuntu/Debian: sudo apt install flex gcc
- On macOS: brew install flex
- If "-lfl" fails, the compile script will try "-ll" automatically

FILE STRUCTURE
--------------
*.l files: Flex source files (lexical analyzer definitions)
Executables: Generated after running compile_flex.sh
sample_input.txt: Test input for exercises
