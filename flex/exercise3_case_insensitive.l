%{
#include <stdio.h>
#include <stdlib.h>
%}

%option case-insensitive

%%

hello {
    printf("Matched (case-insensitive): '%s'\n", yytext);
}

world {
    printf("Matched (case-insensitive): '%s'\n", yytext);
}

hi|hey|greetings {
    printf("Greeting matched: '%s'\n", yytext);
}

\n { }
[ \t]+ { }

. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Case-Insensitive Pattern Matching ===\n");
    printf("Enter text (Ctrl+D to end):\n");
    yylex();
    printf("\n=== Matching Complete ===\n");
    return 0;
}
