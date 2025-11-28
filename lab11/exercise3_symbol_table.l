%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[64];
    char type[32];
} Symbol;

Symbol symbol_table[100];
int symbol_count = 0;

void add_symbol(const char* name, const char* type) {
    for (int i = 0; i < symbol_count; i++) {
        if (strcmp(symbol_table[i].name, name) == 0) return;
    }
    strncpy(symbol_table[symbol_count].name, name, 63);
    strncpy(symbol_table[symbol_count].type, type, 31);
    symbol_count++;
}

%}

DIGIT [0-9]
ID [a-zA-Z_][a-zA-Z0-9_]*

%%

"int"|"float"|"char"|"void" {
    add_symbol(yytext, "Keyword");
}

"if"|"else"|"while"|"for"|"return" {
    add_symbol(yytext, "Keyword");
}

{ID} {
    add_symbol(yytext, "Identifier");
}

{DIGIT}+ { }
[ \t\n]+ { }
. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Symbol Table Generator ===\n");
    printf("Enter code (Ctrl+D to end):\n");
    yylex();
    printf("\n=== Symbol Table ===\n");
    printf("%-20s %-20s\n", "Symbol", "Type");
    printf("----------------------------------------\n");
    for (int i = 0; i < symbol_count; i++) {
        printf("%-20s %-20s\n", symbol_table[i].name, symbol_table[i].type);
    }
    printf("\nTotal symbols: %d\n", symbol_count);
    return 0;
}
