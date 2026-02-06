@echo off
REM ============================================
REM Ejecutar Analizador Lexico - Windows
REM ============================================

echo.
echo ================================================
echo   ANALIZADOR LEXICO CON FLEX
echo   Iniciando aplicacion...
echo ================================================
echo.

REM Verificar Python
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python no esta instalado
    echo.
    echo Por favor instala Python desde:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANTE: Marca "Add Python to PATH" durante la instalacion
    echo.
    pause
    exit /b 1
)

REM Verificar tkinter
python -c "import tkinter" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Tkinter no esta disponible
    echo.
    echo Tkinter viene incluido con Python.
    echo Si tienes problemas, reinstala Python.
    echo.
    pause
    exit /b 1
)

echo [OK] Todas las dependencias estan instaladas
echo.
echo Abriendo interfaz grafica...
echo.

REM Ejecutar la aplicacion
python gui.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Hubo un problema al ejecutar la aplicacion
    echo.
    pause
    exit /b 1
)
