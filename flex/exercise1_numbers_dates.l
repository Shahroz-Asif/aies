%{
#include <stdio.h>
#include <stdlib.h>
%}

DIGIT [0-9]
FLOAT {DIGIT}+"."{DIGIT}+
INTEGER {DIGIT}+
DATE_MMDDYYYY {DIGIT}{2}"/"{DIGIT}{2}"/"{DIGIT}{4}
DATE_DDMMYYYY {DIGIT}{2}"-"{DIGIT}{2}"-"{DIGIT}{4}
DATE_YYYYMMDD {DIGIT}{4}"-"{DIGIT}{2}"-"{DIGIT}{2}

%%

{DATE_MMDDYYYY} {
    printf("Date (MM/DD/YYYY): %s\n", yytext);
}

{DATE_DDMMYYYY} {
    printf("Date (DD-MM-YYYY): %s\n", yytext);
}

{DATE_YYYYMMDD} {
    printf("Date (YYYY-MM-DD): %s\n", yytext);
}

{FLOAT} {
    printf("Float: %s\n", yytext);
}

{INTEGER} {
    printf("Integer: %s\n", yytext);
}

[ \t\n]+ { }
. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Number and Date Pattern Matcher ===\n");
    printf("Enter text (Ctrl+D to end):\n");
    yylex();
    printf("\n=== Pattern Matching Complete ===\n");
    return 0;
}
