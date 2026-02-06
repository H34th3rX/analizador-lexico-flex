%{
/*
 * Analizador Léxico para Mini Lenguaje de Programación
 * Creado con FLEX
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Estructura para almacenar tokens */
typedef struct {
    char *tipo;
    char *valor;
    int linea;
    int columna;
} Token;

Token tokens[1000];
int token_count = 0;
int linea_actual = 1;
int columna_actual = 1;

void agregar_token(const char *tipo, const char *valor) {
    tokens[token_count].tipo = strdup(tipo);
    tokens[token_count].valor = strdup(valor);
    tokens[token_count].linea = linea_actual;
    tokens[token_count].columna = columna_actual;
    token_count++;
    columna_actual += strlen(valor);
}

void imprimir_tokens() {
    printf("TOKENS_START\n");
    for (int i = 0; i < token_count; i++) {
        printf("%s|%s|%d|%d\n", 
               tokens[i].tipo, 
               tokens[i].valor, 
               tokens[i].linea, 
               tokens[i].columna);
    }
    printf("TOKENS_END\n");
}

void limpiar_tokens() {
    for (int i = 0; i < token_count; i++) {
        free(tokens[i].tipo);
        free(tokens[i].valor);
    }
    token_count = 0;
    linea_actual = 1;
    columna_actual = 1;
}
%}

/* Definiciones de patrones */
DIGITO      [0-9]
LETRA       [a-zA-Z]
ENTERO      {DIGITO}+
DECIMAL     {DIGITO}+\.{DIGITO}+
ID          {LETRA}({LETRA}|{DIGITO}|_)*
ESPACIO     [ \t]+
COMENTARIO  "//".*

%%

    /* Palabras reservadas */
"int"       { agregar_token("PALABRA_RESERVADA", yytext); }
"float"     { agregar_token("PALABRA_RESERVADA", yytext); }
"if"        { agregar_token("PALABRA_RESERVADA", yytext); }
"else"      { agregar_token("PALABRA_RESERVADA", yytext); }
"while"     { agregar_token("PALABRA_RESERVADA", yytext); }
"for"       { agregar_token("PALABRA_RESERVADA", yytext); }
"return"    { agregar_token("PALABRA_RESERVADA", yytext); }
"print"     { agregar_token("PALABRA_RESERVADA", yytext); }

    /* Números */
{DECIMAL}   { agregar_token("NUMERO_DECIMAL", yytext); }
{ENTERO}    { agregar_token("NUMERO_ENTERO", yytext); }

    /* Identificadores */
{ID}        { agregar_token("IDENTIFICADOR", yytext); }

    /* Operadores aritméticos */
"+"         { agregar_token("OPERADOR_ARITMETICO", yytext); }
"-"         { agregar_token("OPERADOR_ARITMETICO", yytext); }
"*"         { agregar_token("OPERADOR_ARITMETICO", yytext); }
"/"         { agregar_token("OPERADOR_ARITMETICO", yytext); }
"%"         { agregar_token("OPERADOR_ARITMETICO", yytext); }

    /* Operadores relacionales */
"=="        { agregar_token("OPERADOR_RELACIONAL", yytext); }
"!="        { agregar_token("OPERADOR_RELACIONAL", yytext); }
"<"         { agregar_token("OPERADOR_RELACIONAL", yytext); }
">"         { agregar_token("OPERADOR_RELACIONAL", yytext); }
"<="        { agregar_token("OPERADOR_RELACIONAL", yytext); }
">="        { agregar_token("OPERADOR_RELACIONAL", yytext); }

    /* Operadores lógicos */
"&&"        { agregar_token("OPERADOR_LOGICO", yytext); }
"||"        { agregar_token("OPERADOR_LOGICO", yytext); }
"!"         { agregar_token("OPERADOR_LOGICO", yytext); }

    /* Operador de asignación */
"="         { agregar_token("ASIGNACION", yytext); }

    /* Delimitadores */
"("         { agregar_token("PARENTESIS_IZQ", yytext); }
")"         { agregar_token("PARENTESIS_DER", yytext); }
"{"         { agregar_token("LLAVE_IZQ", yytext); }
"}"         { agregar_token("LLAVE_DER", yytext); }
";"         { agregar_token("PUNTO_COMA", yytext); }
","         { agregar_token("COMA", yytext); }

    /* Comentarios */
{COMENTARIO} { agregar_token("COMENTARIO", yytext); }

    /* Nueva línea */
\n          { linea_actual++; columna_actual = 1; }

    /* Espacios en blanco */
{ESPACIO}   { columna_actual += yyleng; }

    /* Error: carácter no reconocido */
.           { 
                char error[100];
                sprintf(error, "Caracter no reconocido: '%s'", yytext);
                agregar_token("ERROR", error); 
            }

%%

int yywrap() {
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Uso: %s <archivo_entrada>\n", argv[0]);
        return 1;
    }
    
    FILE *archivo = fopen(argv[1], "r");
    if (!archivo) {
        fprintf(stderr, "Error: No se pudo abrir el archivo '%s'\n", argv[1]);
        return 1;
    }
    
    yyin = archivo;
    yylex();
    imprimir_tokens();
    limpiar_tokens();
    fclose(archivo);
    
    return 0;
}
