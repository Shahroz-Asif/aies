%{
#include <stdio.h>
#include <stdlib.h>

int single_line_comments = 0;
int multi_line_comments = 0;
%}

DIGIT [0-9]

%x COMMENT

%%

"//".*\n {
    printf("Single-line comment: %s", yytext);
    single_line_comments++;
}

"/*" {
    BEGIN(COMMENT);
    printf("Multi-line comment start\n");
}

<COMMENT>"*/" {
    BEGIN(INITIAL);
    printf("Multi-line comment end\n");
    multi_line_comments++;
}

<COMMENT>. { }
<COMMENT>\n { }

[a-zA-Z_][a-zA-Z0-9_]* { printf("Token: %s\n", yytext); }
{DIGIT}+ { }
[ \t\n]+ { }
. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Comment Support ===\n");
    printf("Enter code (Ctrl+D to end):\n");
    yylex();
    printf("\n=== Summary ===\n");
    printf("Single-line comments: %d\n", single_line_comments);
    printf("Multi-line comments: %d\n", multi_line_comments);
    return 0;
}
