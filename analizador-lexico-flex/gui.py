#!/usr/bin/env python3
"""
Analizador Léxico - Interfaz Gráfica
Aplicación gráfica para analizar código fuente usando FLEX
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import subprocess
import os
import tempfile
import re
import sys

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import subprocess
import os
import tempfile
import re
import sys

class AnalizadorLexicoPython:
    """
    Analizador Léxico implementado en Python puro
    Funciona como fallback cuando FLEX no está disponible
    """
    
    def __init__(self):
        # Definir tokens y sus patrones (expresiones regulares)
        self.patrones = [
            # Comentarios (debe ir primero)
            (r'//.*', 'COMENTARIO'),
            
            # Palabras reservadas
            (r'\bint\b', 'PALABRA_RESERVADA'),
            (r'\bfloat\b', 'PALABRA_RESERVADA'),
            (r'\bif\b', 'PALABRA_RESERVADA'),
            (r'\belse\b', 'PALABRA_RESERVADA'),
            (r'\bwhile\b', 'PALABRA_RESERVADA'),
            (r'\bfor\b', 'PALABRA_RESERVADA'),
            (r'\breturn\b', 'PALABRA_RESERVADA'),
            (r'\bprint\b', 'PALABRA_RESERVADA'),
            
            # Números (decimales antes que enteros)
            (r'\d+\.\d+', 'NUMERO_DECIMAL'),
            (r'\d+', 'NUMERO_ENTERO'),
            
            # Operadores relacionales (antes de operadores simples)
            (r'==', 'OPERADOR_RELACIONAL'),
            (r'!=', 'OPERADOR_RELACIONAL'),
            (r'<=', 'OPERADOR_RELACIONAL'),
            (r'>=', 'OPERADOR_RELACIONAL'),
            
            # Operadores lógicos
            (r'&&', 'OPERADOR_LOGICO'),
            (r'\|\|', 'OPERADOR_LOGICO'),
            
            # Operadores simples
            (r'<', 'OPERADOR_RELACIONAL'),
            (r'>', 'OPERADOR_RELACIONAL'),
            (r'\+', 'OPERADOR_ARITMETICO'),
            (r'-', 'OPERADOR_ARITMETICO'),
            (r'\*', 'OPERADOR_ARITMETICO'),
            (r'/', 'OPERADOR_ARITMETICO'),
            (r'%', 'OPERADOR_ARITMETICO'),
            (r'!', 'OPERADOR_LOGICO'),
            
            # Asignación
            (r'=', 'ASIGNACION'),
            
            # Identificadores
            (r'[a-zA-Z_][a-zA-Z0-9_]*', 'IDENTIFICADOR'),
            
            # Delimitadores
            (r'\(', 'PARENTESIS_IZQ'),
            (r'\)', 'PARENTESIS_DER'),
            (r'\{', 'LLAVE_IZQ'),
            (r'\}', 'LLAVE_DER'),
            (r';', 'PUNTO_COMA'),
            (r',', 'COMA'),
            
            # Espacios y saltos de línea (ignorar)
            (r'[ \t]+', None),
            (r'\n', 'NEWLINE'),
        ]
        
        # Compilar patrones
        self.reglas = [(re.compile(patron), tipo) for patron, tipo in self.patrones]
    
    def analizar(self, codigo):
        """
        Analiza el código y retorna lista de tokens
        """
        tokens = []
        linea = 1
        columna = 1
        pos = 0
        
        while pos < len(codigo):
            match_encontrado = False
            
            # Intentar cada patrón
            for regex, tipo in self.reglas:
                match = regex.match(codigo, pos)
                if match:
                    valor = match.group(0)
                    
                    if tipo == 'NEWLINE':
                        linea += 1
                        columna = 1
                    elif tipo is not None:  # Ignorar espacios
                        tokens.append({
                            'tipo': tipo,
                            'valor': valor,
                            'linea': linea,
                            'columna': columna
                        })
                    
                    # Avanzar posición
                    if tipo != 'NEWLINE':
                        columna += len(valor)
                    pos = match.end()
                    match_encontrado = True
                    break
            
            # Si no se encontró ningún patrón, es un error
            if not match_encontrado:
                tokens.append({
                    'tipo': 'ERROR',
                    'valor': f"Caracter no reconocido: '{codigo[pos]}'",
                    'linea': linea,
                    'columna': columna
                })
                pos += 1
                columna += 1
        
        return tokens

class AnalizadorLexicoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador Léxico - Proyecto Compiladores")
        self.root.geometry("1200x700")
        
        # Inicializar analizador léxico en Python
        self.analizador_python = AnalizadorLexicoPython()
        
        # Verificar si existe el ejecutable del lexer (opcional)
        self.lexer_executable = "./lexer"
        if sys.platform == "win32":
            self.lexer_executable = "lexer.exe"
        
        # Usar analizador Python por defecto
        self.usar_python = True
        if os.path.exists(self.lexer_executable):
            self.usar_python = False  # Usar FLEX si está disponible
        
        # Configurar estilo
        self.configurar_estilos()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Código de ejemplo
        self.cargar_ejemplo()
    
    def configurar_estilos(self):
        """Configurar colores y estilos de la aplicación"""
        self.root.configure(bg='#2b2b2b')
        
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores personalizados
        style.configure('TFrame', background='#2b2b2b')
        style.configure('TLabel', background='#2b2b2b', foreground='#ffffff', 
                       font=('Arial', 10))
        style.configure('Title.TLabel', background='#2b2b2b', foreground='#4CAF50', 
                       font=('Arial', 14, 'bold'))
        style.configure('TButton', background='#4CAF50', foreground='#ffffff', 
                       font=('Arial', 10, 'bold'), padding=10)
        style.map('TButton', background=[('active', '#45a049')])
    
    def crear_interfaz(self):
        """Crear todos los componentes de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar peso de filas y columnas
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="Analizador Léxico", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        # Panel izquierdo - Editor de código
        self.crear_panel_editor(main_frame)
        
        # Panel derecho - Resultados
        self.crear_panel_resultados(main_frame)
        
        # Botones de control
        self.crear_botones_control(main_frame)
    
    def crear_panel_editor(self, parent):
        """Crear el panel del editor de código"""
        editor_frame = ttk.Frame(parent)
        editor_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        editor_frame.columnconfigure(0, weight=1)
        editor_frame.rowconfigure(1, weight=1)
        
        # Etiqueta
        label = ttk.Label(editor_frame, text="Código Fuente", font=('Arial', 11, 'bold'))
        label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Editor de texto
        self.text_editor = scrolledtext.ScrolledText(
            editor_frame,
            wrap=tk.WORD,
            font=('Consolas', 11),
            bg='#1e1e1e',
            fg='#d4d4d4',
            insertbackground='white',
            selectbackground='#264f78',
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.text_editor.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Números de línea (simulado con colores)
        self.text_editor.tag_configure("keyword", foreground="#569cd6")
        self.text_editor.tag_configure("number", foreground="#b5cea8")
        self.text_editor.tag_configure("comment", foreground="#6a9955")
    
    def crear_panel_resultados(self, parent):
        """Crear el panel de resultados del análisis"""
        results_frame = ttk.Frame(parent)
        results_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Etiqueta
        label = ttk.Label(results_frame, text="Tokens Identificados", 
                         font=('Arial', 11, 'bold'))
        label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Tabla de tokens
        self.crear_tabla_tokens(results_frame)
    
    def crear_tabla_tokens(self, parent):
        """Crear la tabla para mostrar los tokens"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent)
        table_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Crear Treeview
        columns = ('tipo', 'valor', 'linea', 'columna')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=20)
        
        # Definir encabezados
        self.tree.heading('tipo', text='Tipo de Token')
        self.tree.heading('valor', text='Valor')
        self.tree.heading('linea', text='Línea')
        self.tree.heading('columna', text='Columna')
        
        # Definir anchos de columnas
        self.tree.column('tipo', width=180)
        self.tree.column('valor', width=120)
        self.tree.column('linea', width=60)
        self.tree.column('columna', width=60)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Ubicar elementos
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Estilos para colores alternados
        self.tree.tag_configure('evenrow', background='#3c3c3c')
        self.tree.tag_configure('oddrow', background='#2d2d2d')
        self.tree.tag_configure('error', background='#5c2929', foreground='#ff6b6b')
    
    def crear_botones_control(self, parent):
        """Crear los botones de control"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        
        # Botón Analizar
        btn_analizar = tk.Button(
            button_frame,
            text="Analizar",
            command=self.analizar_codigo,
            bg='#4CAF50',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=30,
            pady=12,
            relief=tk.FLAT,
            cursor='hand2',
            borderwidth=0
        )
        btn_analizar.grid(row=0, column=0, padx=8)
        
        # Botón Limpiar
        btn_limpiar = tk.Button(
            button_frame,
            text="Limpiar",
            command=self.limpiar,
            bg='#607D8B',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=30,
            pady=12,
            relief=tk.FLAT,
            cursor='hand2',
            borderwidth=0
        )
        btn_limpiar.grid(row=0, column=1, padx=8)
        
        # Botón Cargar Ejemplo
        btn_ejemplo = tk.Button(
            button_frame,
            text="Cargar Ejemplo",
            command=self.cargar_ejemplo,
            bg='#2196F3',
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=30,
            pady=12,
            relief=tk.FLAT,
            cursor='hand2',
            borderwidth=0
        )
        btn_ejemplo.grid(row=0, column=2, padx=8)
    
    def analizar_codigo(self):
        """Analizar el código usando el analizador léxico"""
        # Obtener el código del editor
        codigo = self.text_editor.get("1.0", tk.END)
        
        if not codigo.strip():
            messagebox.showwarning("Advertencia", "El editor está vacío")
            return
        
        # Limpiar tokens anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            # Usar analizador Python
            if self.usar_python:
                tokens = self.analizador_python.analizar(codigo)
                self.mostrar_tokens_python(tokens)
            else:
                # Usar ejecutable FLEX si está disponible
                self.analizar_con_flex(codigo)
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar:\n{str(e)}")
    
    def mostrar_tokens_python(self, tokens):
        """Mostrar tokens del analizador Python en la tabla"""
        token_count = 0
        error_count = 0
        
        for token in tokens:
            tipo = token['tipo']
            valor = token['valor']
            linea = token['linea']
            columna = token['columna']
            
            # Determinar el tag (color) según el tipo
            tag = 'evenrow' if token_count % 2 == 0 else 'oddrow'
            if tipo == 'ERROR':
                tag = 'error'
                error_count += 1
            
            self.tree.insert('', tk.END, values=(tipo, valor, linea, columna), 
                           tags=(tag,))
            token_count += 1
        
        # Mostrar resumen
        mensaje = f"Análisis completado\n\n"
        mensaje += f"Total de tokens: {token_count}\n"
        if error_count > 0:
            mensaje += f"Errores encontrados: {error_count}"
        else:
            mensaje += f"Sin errores léxicos"
        
        messagebox.showinfo("Análisis Completado", mensaje)
    
    def analizar_con_flex(self, codigo):
        """Analizar usando el ejecutable FLEX compilado"""
        # Crear archivo temporal
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
            tmp.write(codigo)
            tmp_filename = tmp.name
        
        try:
            # Ejecutar el lexer
            result = subprocess.run(
                [self.lexer_executable, tmp_filename],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            # Procesar resultados
            if result.returncode == 0:
                self.procesar_tokens(result.stdout)
            else:
                messagebox.showerror("Error", f"Error al ejecutar el lexer:\n{result.stderr}")
        
        except subprocess.TimeoutExpired:
            messagebox.showerror("Error", "El análisis tomó demasiado tiempo")
        except FileNotFoundError:
            messagebox.showerror("Error", 
                f"No se encontró el ejecutable: {self.lexer_executable}\n\n"
                "Usando analizador Python integrado...")
            self.usar_python = True
            self.analizar_codigo()
        except Exception as e:
            messagebox.showerror("Error", f"Error inesperado:\n{str(e)}")
        finally:
            # Eliminar archivo temporal
            if os.path.exists(tmp_filename):
                os.remove(tmp_filename)
    
    def procesar_tokens(self, output):
        """Procesar la salida del lexer y mostrar tokens"""
        lines = output.strip().split('\n')
        
        in_tokens = False
        token_count = 0
        error_count = 0
        
        for line in lines:
            if line == "TOKENS_START":
                in_tokens = True
                continue
            elif line == "TOKENS_END":
                break
            elif in_tokens and line.strip():
                parts = line.split('|')
                if len(parts) == 4:
                    tipo, valor, linea, columna = parts
                    
                    # Determinar el tag (color) según el tipo
                    tag = 'evenrow' if token_count % 2 == 0 else 'oddrow'
                    if tipo == 'ERROR':
                        tag = 'error'
                        error_count += 1
                    
                    self.tree.insert('', tk.END, values=(tipo, valor, linea, columna), 
                                   tags=(tag,))
                    token_count += 1
        
        # Mostrar resumen
        mensaje = f"✅ Análisis completado\n\n"
        mensaje += f"Total de tokens: {token_count}\n"
        if error_count > 0:
            mensaje += f"⚠️ Errores encontrados: {error_count}"
        else:
            mensaje += f"✨ Sin errores léxicos"
        
        messagebox.showinfo("Análisis Completado", mensaje)
    
    def limpiar(self):
        """Limpiar el editor y los resultados"""
        self.text_editor.delete("1.0", tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
    
    def cargar_ejemplo(self):
        """Cargar código de ejemplo"""
        ejemplo = """// Programa de cálculo de estadísticas
int total;
int contador;
int numero;
float promedio;
float maximo;
float minimo;

// Inicializar variables
total = 0;
contador = 0;
maximo = 0.0;
minimo = 999.9;

// Bucle para procesar números
while (contador < 20) {
    numero = contador * 2;
    total = total + numero;
    contador = contador + 1;
    
    // Calcular estadísticas
    if (numero > maximo) {
        maximo = numero;
    }
    
    if (numero < minimo) {
        minimo = numero;
    }
    
    // Imprimir progreso
    if (contador % 5 == 0) {
        print(contador);
        print(total);
    }
}

// Calcular promedio
promedio = total / contador;

// Mostrar resultados finales
if (promedio > 15.0 && promedio < 25.0) {
    print(promedio);
    print(maximo);
    print(minimo);
} else {
    print(total);
}

// Bucle for adicional
for (contador = 0; contador < 10; contador = contador + 1) {
    numero = contador * contador;
    
    if (numero >= 25 && numero <= 81) {
        total = total + numero;
    } else {
        total = total - 1;
    }
}

// Validación final
if (total != 0 || promedio > 0.0) {
    if (!(total < 0)) {
        return total;
    }
}
"""
        self.text_editor.delete("1.0", tk.END)
        self.text_editor.insert("1.0", ejemplo)

def main():
    root = tk.Tk()
    app = AnalizadorLexicoGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
