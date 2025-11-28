%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
%}

%option case-insensitive

%%

.*weather.* {
    printf("Bot: The current weather is sunny with 25°C.\n");
}

.*temperature.* {
    printf("Bot: The temperature is 25°C.\n");
}

.*rain.* {
    printf("Bot: No rain expected today.\n");
}

.*forecast.* {
    printf("Bot: Forecast: Sunny for the next 3 days.\n");
}

hello|hi|hey {
    printf("Bot: Hello! I'm your weather assistant.\n");
}

bye|goodbye|exit|quit {
    printf("Bot: Goodbye! Have a great day!\n");
    exit(0);
}

\n { }
[ \t]+ { }

. { }

%%

int yywrap() {
    return 1;
}

int main() {
    printf("=== Weather Chatbot ===\n");
    printf("Ask about weather (type 'bye' to exit):\n\n");
    yylex();
    return 0;
}
