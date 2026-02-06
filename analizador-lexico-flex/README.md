# Analizador Léxico con FLEX

Analizador léxico para un mini lenguaje de programación desarrollado con FLEX e interfaz gráfica en Python.

---

## Instalación

### Requisitos

- Python 3.8 o superior
- FLEX (opcional)
- GCC (opcional)

### Windows

1. **Instalar Python**
   - Descargar desde [python.org](https://www.python.org/downloads/)
   - **Importante:** Marcar "Add Python to PATH" durante la instalación

2. **Ejecutar la aplicación**
   ```cmd
   run_windows.bat
   ```

3. **Crear ejecutable (opcional)**
   ```cmd
   build_exe.bat
   ```
   El archivo .exe se generará en la carpeta `dist/`

### Linux/Mac

1. **Instalar dependencias**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install python3 python3-tk flex gcc
   
   # macOS
   brew install flex gcc
   ```

2. **Compilar (opcional)**
   ```bash
   chmod +x compile.sh
   ./compile.sh
   ```

3. **Ejecutar**
   ```bash
   python3 gui.py
   ```

---

## Uso

1. **Abrir la aplicación**
   - Windows: Doble clic en `run_windows.bat`
   - Linux/Mac: Ejecutar `python3 gui.py`

2. **Cargar ejemplo**
   - Clic en el botón "Cargar Ejemplo"

3. **Analizar código**
   - Clic en el botón "Analizar"
   - Los tokens se mostrarán en la tabla de la derecha

4. **Escribir código propio**
   - Escribir en el editor izquierdo
   - Clic en "Analizar"

---

## Lenguaje Soportado

El analizador reconoce los siguientes elementos:

### Palabras Reservadas
```
int, float, if, else, while, for, return, print
```

### Identificadores
Nombres de variables que comienzan con letra o guion bajo:
```
x, contador, temp_value, variable123
```

### Números
- **Enteros:** `0`, `42`, `1000`
- **Decimales:** `3.14`, `0.5`, `99.99`

### Operadores

**Aritméticos:**
```
+  -  *  /  %
```

**Relacionales:**
```
==  !=  <  >  <=  >=
```

**Lógicos:**
```
&&  ||  !
```

**Asignación:**
```
=
```

### Delimitadores
```
(  )  {  }  ;  ,
```

### Comentarios
```c
// Comentario de una línea
```

---

## Ejemplo de Código

```c
// Declaración de variables
int contador;
float promedio;

// Inicialización
contador = 0;
promedio = 0.0;

// Estructura de control
while (contador < 10) {
    contador = contador + 1;
    promedio = promedio + 5.5;
    print(contador);
}

// Condicional
if (contador == 10) {
    print(promedio);
}
```

---

## Tokens Generados

El analizador clasifica el código en estos tipos de tokens:

| Tipo | Descripción | Ejemplo |
|------|-------------|---------|
| PALABRA_RESERVADA | Palabras clave del lenguaje | `int`, `while` |
| IDENTIFICADOR | Nombres de variables | `contador`, `x` |
| NUMERO_ENTERO | Números sin decimales | `42`, `100` |
| NUMERO_DECIMAL | Números con decimales | `3.14`, `0.5` |
| OPERADOR_ARITMETICO | Operadores matemáticos | `+`, `-`, `*` |
| OPERADOR_RELACIONAL | Operadores de comparación | `==`, `<`, `>=` |
| OPERADOR_LOGICO | Operadores lógicos | `&&`, `||`, `!` |
| ASIGNACION | Operador de asignación | `=` |
| PARENTESIS_IZQ | Paréntesis izquierdo | `(` |
| PARENTESIS_DER | Paréntesis derecho | `)` |
| LLAVE_IZQ | Llave izquierda | `{` |
| LLAVE_DER | Llave derecha | `}` |
| PUNTO_COMA | Punto y coma | `;` |
| COMA | Coma | `,` |
| COMENTARIO | Comentarios | `// texto` |
| ERROR | Caracteres no reconocidos | - |

---

## Estructura del Proyecto

```
analizador-lexico-flex/
│
├── lexer.l              # Definición FLEX del analizador
├── gui.py               # Interfaz gráfica
├── ejemplo.txt          # Código de ejemplo
│
├── compile.sh           # Compilación Linux/Mac
├── compile.bat          # Compilación Windows
├── run_windows.bat      # Ejecución Windows
├── build_exe.bat        # Crear ejecutable .exe
│
├── docs/
│   └── automata.md      # Documentación del autómata
│
└── README.md            # Este archivo
```

---

## Funcionamiento Interno

El proyecto incluye dos implementaciones del analizador léxico:

1. **FLEX (lexer.l)** - Analizador compilado en C
   - Usado en Linux/Mac después de compilar
   - Más rápido y eficiente

2. **Python (integrado en gui.py)** - Analizador en Python puro
   - Usado automáticamente si FLEX no está disponible
   - Portabilidad garantizada

Ambos reconocen exactamente los mismos tokens usando las mismas reglas.

---

## Crear Ejecutable para Entregar

Para generar un archivo .exe portable:

```cmd
build_exe.bat
```

El ejecutable se creará en `dist/AnalizadorLexico.exe` y:
- No requiere Python instalado
- Es completamente portable
- Incluye todo lo necesario
- Pesa aproximadamente 40-50 MB

---

## Solución de Problemas

### Windows: "Python no se reconoce como comando"
- Reinstalar Python marcando "Add Python to PATH"
- O agregar manualmente a PATH: `C:\Python3X`

### Error al ejecutar la aplicación
```cmd
python --version
```
Debe mostrar Python 3.8 o superior

### No se muestran los tokens
- Verificar que el código tenga sintaxis válida
- Revisar que no haya caracteres especiales no soportados

---

## Licencia

MIT License - Ver archivo LICENSE para detalles

---

## Autor

Proyecto académico de Compiladores - 2026
