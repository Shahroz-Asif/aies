%{
#include <stdio.h>
#include <stdlib.h>

int keyword_count = 0;
int identifier_count = 0;
%}

DIGIT [0-9]
ID_START [a-zA-Z_]
ID_CONT [a-zA-Z0-9_]
IDENTIFIER {ID_START}{ID_CONT}*

%%

"if"|"else"|"while"|"for"|"return"|"int"|"float"|"void"|"char" {
    printf("Keyword: %s\n", yytext);
    keyword_count++;
}

{IDENTIFIER} {
    printf("Identifier: %s\n", yytext);
    identifier_count++;
}

{DIGIT}+ { }
[ \t\n]+ { }
. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Token Counter ===\n");
    printf("Enter code (Ctrl+D to end):\n");
    yylex();
    printf("\n=== Summary ===\n");
    printf("Keywords: %d\n", keyword_count);
    printf("Identifiers: %d\n", identifier_count);
    return 0;
}
