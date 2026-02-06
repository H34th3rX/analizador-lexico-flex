# 🤖 Autómata Finito Determinista - Documentación Detallada

## Índice
1. [Introducción](#introducción)
2. [Autómatas por Tipo de Token](#autómatas-por-tipo-de-token)
3. [Tabla de Transiciones Completa](#tabla-de-transiciones-completa)
4. [Implementación en FLEX](#implementación-en-flex)
5. [Ejemplos de Reconocimiento](#ejemplos-de-reconocimiento)

---

## Introducción

Un **Autómata Finito Determinista (AFD)** es una máquina abstracta que reconoce patrones en cadenas de caracteres. Nuestro analizador léxico utiliza múltiples autómatas que trabajan en conjunto para identificar tokens.

### Componentes de un AFD

- **Q**: Conjunto finito de estados
- **Σ**: Alfabeto de entrada
- **δ**: Función de transición (Q × Σ → Q)
- **q₀**: Estado inicial
- **F**: Conjunto de estados finales

---

## Autómatas por Tipo de Token

### 1. Autómata para Identificadores y Palabras Reservadas

```
Expresión Regular: [a-zA-Z]([a-zA-Z0-9_])*
```

#### Diagrama de Estados

```
        letra
    ┌──────────┐
    │          ▼
    │     ┌────────┐  letra, dígito, _
    │     │   q1   │◄─────────────────┐
    │     │(ACEPTA)│                  │
    │     └────┬───┘                  │
    │          │                      │
 ┌──┴──┐      │otro                  │
 │ q0  │      ▼                      │
 │START│   ┌──────┐                  │
 └──┬──┘   │ FIN  │                  │
    │      └──────┘                  │
    │                                │
    │      ┌─────────────────────────┘
    │      │
    └──────┘
```

#### Implementación en FLEX

```flex
LETRA       [a-zA-Z]
DIGITO      [0-9]
ID          {LETRA}({LETRA}|{DIGITO}|_)*

{ID}        { 
                // Verificar si es palabra reservada
                if (es_palabra_reservada(yytext)) {
                    agregar_token("PALABRA_RESERVADA", yytext);
                } else {
                    agregar_token("IDENTIFICADOR", yytext); 
                }
            }
```

#### Tabla de Transiciones

| Estado | Entrada | Siguiente | Acción |
|--------|---------|-----------|--------|
| q0     | letra   | q1        | Guardar |
| q1     | letra   | q1        | Guardar |
| q1     | dígito  | q1        | Guardar |
| q1     | _       | q1        | Guardar |
| q1     | otro    | ACEPTA    | Token ID |

#### Ejemplos

- `x` → IDENTIFICADOR
- `contador` → IDENTIFICADOR
- `variable_123` → IDENTIFICADOR
- `int` → PALABRA_RESERVADA
- `if` → PALABRA_RESERVADA

---

### 2. Autómata para Números Enteros

```
Expresión Regular: [0-9]+
```

#### Diagrama de Estados

```
           dígito
    ┌──────────────┐
    │              │
    │              ▼
 ┌──┴──┐      ┌────────┐  dígito
 │ q0  │      │   q2   │◄────────┐
 │START├─────►│(ACEPTA)│         │
 └─────┘      └────┬───┘         │
                   │             │
                   │otro         │
                   ▼             │
                ┌──────┐         │
                │ FIN  │         │
                └──────┘         │
                                 │
                  ┌──────────────┘
                  │
```

#### Tabla de Transiciones

| Estado | Entrada | Siguiente | Acción |
|--------|---------|-----------|--------|
| q0     | dígito  | q2        | Guardar |
| q2     | dígito  | q2        | Guardar |
| q2     | otro    | ACEPTA    | Token ENTERO |

#### Ejemplos

- `0` → NUMERO_ENTERO
- `42` → NUMERO_ENTERO
- `1000` → NUMERO_ENTERO

---

### 3. Autómata para Números Decimales

```
Expresión Regular: [0-9]+\.[0-9]+
```

#### Diagrama de Estados

```
        dígito           .            dígito
 ┌─────┐      ┌────┐      ┌────┐      ┌────────┐  dígito
 │ q0  ├─────►│ q3 ├─────►│ q4 ├─────►│   q5   │◄────────┐
 │START│      └──┬─┘      └────┘      │(ACEPTA)│         │
 └─────┘         │                     └────┬───┘         │
                 │                          │             │
                 │                          │otro         │
                 │                          ▼             │
                 │otro                   ┌──────┐         │
                 └──────────────────────►│ FIN  │         │
                                         └──────┘         │
                                                          │
                                           ┌──────────────┘
                                           │
```

#### Tabla de Transiciones

| Estado | Entrada | Siguiente | Acción |
|--------|---------|-----------|--------|
| q0     | dígito  | q3        | Guardar |
| q3     | dígito  | q3        | Guardar |
| q3     | .       | q4        | Guardar |
| q3     | otro    | ACEPTA    | Token ENTERO |
| q4     | dígito  | q5        | Guardar |
| q5     | dígito  | q5        | Guardar |
| q5     | otro    | ACEPTA    | Token DECIMAL |

#### Ejemplos

- `3.14` → NUMERO_DECIMAL
- `0.5` → NUMERO_DECIMAL
- `99.99` → NUMERO_DECIMAL

---

### 4. Autómata para Operadores Relacionales de Doble Carácter

```
Expresión Regular: ==|!=|<=|>=|&&|\|\|
```

#### Diagrama de Estados

```
Para "==" y "!=" y similares:

        =               =
 ┌─────┐      ┌────┐      ┌────────┐
 │ q0  ├─────►│ q6 ├─────►│   q7   │
 │START│      └──┬─┘      │(ACEPTA)│
 └──┬──┘         │        └────────┘
    │            │
    │            │otro
    │!           └──────► ACEPTA (=)
    │
    ▼
 ┌────┐      =       ┌────────┐
 │ q8 ├─────────────►│   q9   │
 └──┬─┘              │(ACEPTA)│
    │                └────────┘
    │otro
    └──────► ACEPTA (!)
```

#### Tabla de Transiciones

| Estado | Entrada | Siguiente | Acción |
|--------|---------|-----------|--------|
| q0     | =       | q6        | Guardar |
| q6     | =       | q7        | Guardar |
| q7     | -       | ACEPTA    | Token == |
| q6     | otro    | ACEPTA    | Token = |
| q0     | !       | q8        | Guardar |
| q8     | =       | q9        | Guardar |
| q9     | -       | ACEPTA    | Token != |
| q8     | otro    | ACEPTA    | Token ! |

#### Ejemplos

- `==` → OPERADOR_RELACIONAL
- `!=` → OPERADOR_RELACIONAL
- `<=` → OPERADOR_RELACIONAL
- `>=` → OPERADOR_RELACIONAL
- `=` → ASIGNACION

---

### 5. Autómata para Comentarios

```
Expresión Regular: //.*
```

#### Diagrama de Estados

```
        /               /            cualquier (excepto \n)
 ┌─────┐      ┌────┐      ┌────┐      ┌────────┐
 │ q0  ├─────►│q10 ├─────►│q11 ├─────►│  q11   │◄──┐
 │START│      └──┬─┘      └──┬─┘      │(ACEPTA)│   │
 └─────┘         │            │        └────┬───┘   │
                 │            │             │       │
                 │otro        │\n           │\n     │
                 ▼            ▼             ▼       │
              ┌──────┐    ┌──────┐     ┌──────┐    │
              │ERROR │    │ FIN  │     │ FIN  │    │
              └──────┘    └──────┘     └──────┘    │
                                                    │
                          cualquier ────────────────┘
```

#### Tabla de Transiciones

| Estado | Entrada    | Siguiente | Acción |
|--------|------------|-----------|--------|
| q0     | /          | q10       | Guardar |
| q10    | /          | q11       | Guardar |
| q11    | cualquier  | q11       | Guardar |
| q11    | \n         | ACEPTA    | Token COMENTARIO |
| q10    | otro       | ERROR     | - |

#### Ejemplos

- `// esto es un comentario` → COMENTARIO
- `// x = 10;` → COMENTARIO

---

## Tabla de Transiciones Completa

### Alfabeto de Entrada (Σ)

```
Σ = { a-z, A-Z, 0-9, _, +, -, *, /, %, =, !, <, >, &, |, 
      (, ), {, }, ;, ,, ., /, \n, espacio, tab }
```

### Estados (Q)

```
Q = { q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, ... }

Donde:
- q0: Estado inicial
- q1: Identificador/Palabra Reservada
- q2: Número entero
- q3: Parte entera de decimal
- q4: Punto decimal
- q5: Número decimal completo
- q6-q9: Operadores de doble carácter
- q10-q11: Comentarios
- ...: Otros estados para operadores simples
```

### Estados Finales (F)

```
F = { q1, q2, q5, q7, q9, q11, ... }
```

---

## Implementación en FLEX

### Estructura General

```flex
%{
    /* Código C */
    #include <stdio.h>
    // ...
%}

/* Definiciones */
DIGITO      [0-9]
LETRA       [a-zA-Z]
ID          {LETRA}({LETRA}|{DIGITO}|_)*

%%

/* Reglas */
{ID}        { /* Acción */ }
{DIGITO}+   { /* Acción */ }
// ...

%%

/* Código adicional */
int main() {
    // ...
}
```

### Ventajas de FLEX

1. **Generación Automática**: FLEX genera el código del autómata automáticamente
2. **Optimización**: El código generado es muy eficiente
3. **Mantenibilidad**: Es fácil agregar nuevos tokens
4. **Estándar Industrial**: Usado en compiladores reales (GCC, etc.)

---

## Ejemplos de Reconocimiento Paso a Paso

### Ejemplo 1: Reconociendo "int"

```
Entrada: "int"

Paso 1: Leer 'i'
  Estado: q0 → q1 (es letra)
  Buffer: "i"

Paso 2: Leer 'n'
  Estado: q1 → q1 (es letra)
  Buffer: "in"

Paso 3: Leer 't'
  Estado: q1 → q1 (es letra)
  Buffer: "int"

Paso 4: Leer ' ' (espacio)
  Estado: q1 → ACEPTA
  Token: PALABRA_RESERVADA("int")
```

### Ejemplo 2: Reconociendo "3.14"

```
Entrada: "3.14"

Paso 1: Leer '3'
  Estado: q0 → q3 (es dígito)
  Buffer: "3"

Paso 2: Leer '.'
  Estado: q3 → q4 (es punto)
  Buffer: "3."

Paso 3: Leer '1'
  Estado: q4 → q5 (es dígito)
  Buffer: "3.1"

Paso 4: Leer '4'
  Estado: q5 → q5 (es dígito)
  Buffer: "3.14"

Paso 5: Leer ';' (otro carácter)
  Estado: q5 → ACEPTA
  Token: NUMERO_DECIMAL("3.14")
```

### Ejemplo 3: Reconociendo "=="

```
Entrada: "=="

Paso 1: Leer '='
  Estado: q0 → q6
  Buffer: "="

Paso 2: Leer '='
  Estado: q6 → q7
  Buffer: "=="

Paso 3: Leer ' ' (espacio)
  Estado: q7 → ACEPTA
  Token: OPERADOR_RELACIONAL("==")
```

### Ejemplo 4: Reconociendo "// comentario"

```
Entrada: "// comentario"

Paso 1: Leer '/'
  Estado: q0 → q10
  Buffer: "/"

Paso 2: Leer '/'
  Estado: q10 → q11
  Buffer: "//"

Paso 3-13: Leer " comentario"
  Estado: q11 → q11 (continúa)
  Buffer: "// comentario"

Paso 14: Leer '\n'
  Estado: q11 → ACEPTA
  Token: COMENTARIO("// comentario")
```

---

## Análisis de Complejidad

### Complejidad Temporal

- **Por token**: O(n), donde n es la longitud del token
- **Total**: O(m), donde m es la longitud total del código fuente

### Complejidad Espacial

- **Buffer**: O(k), donde k es la longitud máxima de un token
- **Tabla de símbolos**: O(t), donde t es el número de tokens

---

## Conclusión

El autómata finito es la base teórica del análisis léxico. FLEX nos permite definir estos autómatas de forma declarativa mediante expresiones regulares, y genera automáticamente un código C eficiente que implementa el reconocimiento de patrones.

Este enfoque combina:
- **Teoría**: Autómatas finitos y expresiones regulares
- **Práctica**: Implementación eficiente con FLEX
- **Usabilidad**: Interfaz gráfica amigable

---

**Nota**: Esta documentación está diseñada para ser presentada en clase. Los diagramas pueden dibujarse en la pizarra durante la explicación.
