#!/bin/bash

# Script de compilación para el Analizador Léxico
echo "🔧 Compilando Analizador Léxico con FLEX..."
echo "============================================"

# Verificar si flex está instalado
if ! command -v flex &> /dev/null; then
    echo "❌ Error: FLEX no está instalado"
    echo ""
    echo "Para instalar FLEX:"
    echo "  - Ubuntu/Debian: sudo apt-get install flex"
    echo "  - macOS: brew install flex"
    echo "  - Windows: Instalar desde http://gnuwin32.sourceforge.net/packages/flex.htm"
    exit 1
fi

# Verificar si gcc está instalado
if ! command -v gcc &> /dev/null; then
    echo "❌ Error: GCC no está instalado"
    echo ""
    echo "Para instalar GCC:"
    echo "  - Ubuntu/Debian: sudo apt-get install gcc"
    echo "  - macOS: xcode-select --install"
    exit 1
fi

# Limpiar archivos anteriores
echo "🧹 Limpiando archivos anteriores..."
rm -f lex.yy.c lexer

# Generar código C con FLEX
echo "⚙️  Generando código C con FLEX..."
flex lexer.l

if [ $? -ne 0 ]; then
    echo "❌ Error al generar código con FLEX"
    exit 1
fi

# Compilar con GCC
echo "🔨 Compilando con GCC..."
gcc lex.yy.c -o lexer -lfl

if [ $? -ne 0 ]; then
    echo "❌ Error al compilar con GCC"
    # Intentar sin -lfl (para algunas distribuciones)
    echo "🔄 Intentando compilación alternativa..."
    gcc lex.yy.c -o lexer
    
    if [ $? -ne 0 ]; then
        echo "❌ Compilación fallida"
        exit 1
    fi
fi

# Verificar que el ejecutable se creó
if [ -f "lexer" ]; then
    chmod +x lexer
    echo ""
    echo "✅ ¡Compilación exitosa!"
    echo ""
    echo "📋 Archivos generados:"
    echo "   - lex.yy.c (código C generado por FLEX)"
    echo "   - lexer (ejecutable del analizador)"
    echo ""
    echo "🚀 Para ejecutar la interfaz gráfica:"
    echo "   python3 gui.py"
    echo ""
    echo "💡 O para usar el lexer directamente desde terminal:"
    echo "   ./lexer archivo_ejemplo.txt"
else
    echo "❌ Error: No se generó el ejecutable"
    exit 1
fi
