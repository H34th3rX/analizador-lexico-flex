@echo off
REM Script de compilación para Windows
echo ============================================
echo Compilando Analizador Lexico con FLEX
echo ============================================
echo.

REM Verificar si flex está instalado
where flex >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: FLEX no esta instalado
    echo.
    echo Para instalar FLEX en Windows:
    echo 1. Descarga desde: http://gnuwin32.sourceforge.net/packages/flex.htm
    echo 2. O instala MinGW/Cygwin que incluye FLEX
    echo.
    pause
    exit /b 1
)

REM Verificar si gcc está instalado
where gcc >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: GCC no esta instalado
    echo.
    echo Para instalar GCC en Windows:
    echo 1. Instala MinGW desde: https://mingw-w64.org/
    echo 2. O instala Cygwin desde: https://www.cygwin.com/
    echo.
    pause
    exit /b 1
)

REM Limpiar archivos anteriores
echo Limpiando archivos anteriores...
if exist lex.yy.c del lex.yy.c
if exist lexer.exe del lexer.exe

REM Generar código C con FLEX
echo Generando codigo C con FLEX...
flex lexer.l

if %ERRORLEVEL% NEQ 0 (
    echo ERROR al generar codigo con FLEX
    pause
    exit /b 1
)

REM Compilar con GCC
echo Compilando con GCC...
gcc lex.yy.c -o lexer.exe

if %ERRORLEVEL% NEQ 0 (
    echo ERROR al compilar con GCC
    pause
    exit /b 1
)

REM Verificar que el ejecutable se creó
if exist lexer.exe (
    echo.
    echo ============================================
    echo Compilacion exitosa!
    echo ============================================
    echo.
    echo Archivos generados:
    echo   - lex.yy.c (codigo C generado por FLEX^)
    echo   - lexer.exe (ejecutable del analizador^)
    echo.
    echo Para ejecutar la interfaz grafica:
    echo   python gui.py
    echo.
    echo O para usar el lexer directamente:
    echo   lexer.exe ejemplo.txt
    echo.
) else (
    echo ERROR: No se genero el ejecutable
    pause
    exit /b 1
)

pause
