#!/bin/bash

# Script para ejecutar el Analizador Léxico

echo "🚀 Iniciando Analizador Léxico..."
echo "================================="
echo ""

# Verificar si el lexer está compilado
if [ ! -f "lexer" ]; then
    echo "⚠️  El lexer no está compilado."
    echo "🔧 Compilando ahora..."
    echo ""
    ./compile.sh
    
    if [ $? -ne 0 ]; then
        echo ""
        echo "❌ Error en la compilación. Por favor, revisa los errores anteriores."
        exit 1
    fi
    echo ""
fi

# Verificar si Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado"
    exit 1
fi

# Verificar si tkinter está disponible
python3 -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Error: Tkinter no está instalado"
    echo ""
    echo "Para instalar Tkinter:"
    echo "  - Ubuntu/Debian: sudo apt-get install python3-tk"
    echo "  - macOS: Ya viene incluido con Python"
    exit 1
fi

# Ejecutar la interfaz gráfica
echo "✨ Abriendo interfaz gráfica..."
python3 gui.py

echo ""
echo "👋 ¡Hasta pronto!"
