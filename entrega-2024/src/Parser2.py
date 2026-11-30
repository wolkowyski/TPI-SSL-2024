import ply.yacc as yacc
from Lexer import tokens, lexer
import os
import tkinter as tk
from tkinter import filedialog, messagebox

#Definicion de Listas FIFO
subdepartamentoscola = []
proyectoscola = []
nombredeldepto  = None
empleadoscola = []

#Definciión de Gramática
def p_expresion_SIGMA(p):
    '''expresion_SIGMA : ILLAVE E COMA V COMA FD DLLAVE
                       | ILLAVE FD COMA V COMA E DLLAVE
                       | ILLAVE E COMA FD COMA V DLLAVE
                       | ILLAVE E COMA V DLLAVE
                       | ILLAVE E COMA FD DLLAVE
                       | ILLAVE E DLLAVE
                       | ILLAVE FD COMA E COMA V DLLAVE
                       | ILLAVE FD COMA E DLLAVE
                       | ILLAVE V COMA E FD DLLAVE
                       | ILLAVE V COMA FD COMA E DLLAVE
                       | ILLAVE V COMA E DLLAVE
                    '''
    print("Parsed SIGMA structure")

def p_contendio_E(p):
    'E : EMPRESAS DOSPUNTOS ICORCHETE EMPRESANT DCORCHETE'
    print("Parsed E structure")
  
def p_contendio_EMPRESANT(p):          
    '''EMPRESANT : ILLAVE EMP DLLAVE 
                 | ILLAVE EMP DLLAVE COMA EMPRESANT'''
    print("Parsed EMPRESANT structure")

def p_contenido_EMP(p):
    '''EMP : N_EMP COMA FUN COMA DIR COMA IN_AN COMA PYMENT COMA LINKNT COMA DPTO
           | N_EMP COMA FUN COMA IN_AN COMA PYMENT COMA DPTO
           | N_EMP COMA FUN COMA DIR COMA IN_AN COMA PYMENT COMA DPTO
           | N_EMP COMA FUN COMA IN_AN COMA PYMENT COMA LINKNT COMA DPTO
           '''
    print("Parsed EMP structure")

def p_contenido_N_EMP(p):
    '''N_EMP : NOMBRE_EMPRESA DOSPUNTOS NOMBREPROPIO
             | NOMBRE_EMPRESA DOSPUNTOS STRING'''
    print("Parsed N_EMP structure")
    with open(ruta_completa, 'a') as archivo:
        archivo.write(f'''<style> body {{background-color : lightgray;}}</style>''')#Le asigna el color gris claro al fondo del documento HTML
        archivo.write(f'''<style> table, th, td {{ border: 1px solid black;
                                                 }}</style>''')
        archivo.write(f'<h1 style="padding: 20px;">{p[3]}</h1>')                    #Nombre empresa con padding de 20px
        archivo.write('\n')

def p_contenido_FUN(p):
    'FUN : FUNDACION DOSPUNTOS INTEGER'
    print("Parsed FUNDACIÓN structure")
    print(p[3])

def p_contenido_DIR(p):
    '''DIR : DIRECCION DOSPUNTOS ILLAVE DIR_DET DLLAVE
           | DIRECCION DOSPUNTOS ILLAVE DLLAVE
           | DIRECCION DOSPUNTOS ILLAVE NULL DLLAVE
           '''
    print("Parsed DIR structure")
    print(p[3])

def p_contenido_DIR_DET(p):
    '''DIR_DET : CAL COMA CIU COMA PAISNT
               | PAISNT COMA CIU COMA CAL
               | CAL COMA PAISNT COMA CIU
               | PAISNT COMA CAL COMA CIU
               | CIU COMA CAL COMA PAISNT
               | CIU COMA PAISNT COMA CAL
               '''
    print("Parsed DIR_DET structure")

def p_CIU(p):
    'CIU : CIUDAD DOSPUNTOS STRING'
    print("Parsed CIU structure")
    print(p[3])

def p_CAL(p):
    'CAL : CALLE DOSPUNTOS STRING'
    print("Parsed CAL structure")
    print(p[3])

def p_PAISNT(p):
    'PAISNT : PAIS DOSPUNTOS STRING'
    print("Parsed PAISNT structure")
    print(p[3])


def p_contenido_IN_AN(p):
    'IN_AN : INGRESOS_ANUALES DOSPUNTOS FLOAT'
    print("Parsed IN_AN structure")
    print(p[3])


def p_contenido_PYMENT(p):
    'PYMENT : PYME DOSPUNTOS BOOLEAN'
    print("Parsed PYMENT structure")
    print(p[3])

def p_contenido_LINKNT(p):
    'LINKNT : LINK DOSPUNTOS URL'
    print("Parsed LINKNT structure")
    print(p[3])
    with open(ruta_completa, 'a') as archivo:
        archivo.write(f'<a href="{p[3]}" style="padding: 20px;" target="_blank"> Cliquee aquí para ser redirigido a la página de la empresa</a> \n') #Link de la empresa

def p_contenido_DPTO(p):
    'DPTO : DEPARTAMENTOS DOSPUNTOS ICORCHETE  DEPARTAMENTO  DCORCHETE'
    print("Parsed DPTO1 structure")

def p_DEPARTAMENTO(p):
    '''DEPARTAMENTO : ILLAVE DTO_DET DLLAVE 
                    | ILLAVE DTO_DET DLLAVE COMA DEPARTAMENTO
                    '''
    print("Parsed DEPARTAMENTO2 structure")


def p_DTO_DET(p):
    '''DTO_DET : NAME1 COMA JEFENT COMA SDPTOS
               | NAME1 COMA SDPTOS
               | SDPTOS COMA NAME1
               | JEFENT COMA NAME1 COMA SDPTOS
               | JEFENT COMA SDPTOS COMA NAME1
               | SDPTOS COMA NAME1 COMA JEFENT
               | NAME1 COMA SDPTOS COMA JEFENT
               | SDPTOS COMA JEFENT COMA NAME1
    '''
    print("Parsed DTO_DET3 structure")#Estructura Recursiva que escribe el departamento, subdepartamento, empleado y sus proyectos
    with open(ruta_completa, 'a') as archivo:
        archivo.write(f'<h2> Departamento : {nombredeldepto} </h2>\n')
        archivo.write(f'<h2> Subdepartamentos : </h2>\n')
    while subdepartamentoscola:
        n = subdepartamentoscola.pop(0)
        with open(ruta_completa, 'a') as archivo:
            archivo.write(f'<h3> {n} </h3>')
        while empleadoscola:
            e = empleadoscola.pop(0)
            with open(ruta_completa, 'a') as archivo:
                archivo.write(f'<h4>Empleado:</h4>')
            with open(ruta_completa, 'a') as archivo:
                archivo.write(f'<ul> ')
                archivo.write(f'<li> {e} </li>')
                archivo.write(f'</ul> ')
                archivo.write(f'')
            with open(ruta_completa, 'a') as archivo:
                archivo.write(f'<h4>Proyectos:</h4>')  
                archivo.write(f'<table> ')
                archivo.write(f'<tr> ')                        
            while proyectoscola:
                    po = proyectoscola.pop(0)
                    with open(ruta_completa, 'a') as archivo:
                        archivo.write(f'<table> ')
                        archivo.write(f'<tr> ')                  
                        archivo.write(f'<td> {po} </td>')                   
                        archivo.write(f'</tr> ')
                        archivo.write(f'</table> ')

def p_NAME1(p):
    '''NAME1 : NOMBRE DOSPUNTOS STRING
            | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = p[3]
    global nombredeldepto
    nombredeldepto = p[0]
    print(p[0])
    
def p_NAME2(p):
    '''NAME2 : NOMBRE DOSPUNTOS STRING
            | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = p[3]
    proyectoscola.append('Nombre: '+p[0])

def p_NAME(p):
    '''NAME : NOMBRE DOSPUNTOS STRING
            | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = p[3]



def p_JEFENT(p):
    '''JEFENT : JEFE DOSPUNTOS NOMBREPROPIO
              | JEFE DOSPUNTOS NULL
              | JEFE DOSPUNTOS STRING '''
    print("Parsed JEFENT structure")
    print(p[3])

def p_SDPTOS(p):
    'SDPTOS : SUBDEPARTAMENTOS DOSPUNTOS ICORCHETE SUBDEPARTAMENTO DCORCHETE'
    print("Parsed SDPTOS structure")

def p_SUBDEPARTAMENTO(p):
    '''SUBDEPARTAMENTO : ILLAVE SDTO_DET DLLAVE 
                       | ILLAVE SDTO_DET DLLAVE COMA SUBDEPARTAMENTO '''
    print("Parsed SUBDEPARTAMENTO structure")

def p_SDTO_DET(p):
    '''SDTO_DET : EMPLEADO COMA JEFENT COMA NAME
                | NAME COMA EMPLEADO COMA JEFENT
                | NAME COMA JEFENT COMA EMPLEADO
                | EMPLEADO COMA NAME COMA JEFENT
                | JEFENT COMA EMPLEADO COMA NAME
                | JEFENT COMA NAME COMA EMPLEADO
                | NAME COMA JEFENT
                | EMPLEADO COMA NAME
                | JEFENT COMA NAME
                | NAME COMA EMPLEADO
                | NAME
                '''
    print("Parsed SDTO_DET structure")
    p[0] = p[1]
    subdepartamentoscola.append(p[1])   #Funcion de encolado
    

def p_EMPLEADO(p):
    '''EMPLEADO : EMPLEADOS DOSPUNTOS ICORCHETE EMPLEADOSNT DCORCHETE
                | EMPLEADOS DOSPUNTOS ICORCHETE ILLAVE DLLAVE DCORCHETE
                | EMPLEADOS DOSPUNTOS NULL
                | EMPLEADOS DOSPUNTOS ICORCHETE DCORCHETE
    '''
    print("Parsed EMPLEADO structure")


def p_EMPLEADOSNT(p):
    '''EMPLEADOSNT : ILLAVE EMPLEADO_D DLLAVE
                   | ILLAVE EMPLEADO_D DLLAVE COMA EMPLEADOSNT'''
    print("Parsed EMPLEADOSNT structure")

def p_EMPLEADO_D(p):
    '''EMPLEADO_D : NAME COMA EDADNT COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT COMA PROYECTOSNT
                  | NAME COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT COMA PROYECTOSNT
                  | NAME COMA EDADNT COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT
                  | NAME COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT
    ''' 
    print("Parsed EMPLEADO structure")
    empleadoscola.append(p[1])#Funcion de encolado

def p_EDADNT(p):
    ''' EDADNT : EDAD DOSPUNTOS INTEGER
               | EDAD DOSPUNTOS NULL
    '''
    print("Parsed EDADNT structure")
    print(p[3])


def p_CARGONT(p):
    '''CARGONT : CARGO DOSPUNTOS PRODUCT_ANALYST
               | CARGO DOSPUNTOS PROJECT_MANAGER
               | CARGO DOSPUNTOS UXDESIGNER
               | CARGO DOSPUNTOS MARKETING_DEVOPS
               | CARGO DOSPUNTOS DB_ADMIN
               | CARGO DOSPUNTOS DEVELOPER
               | CARGO DOSPUNTOS MARKETING
    '''
    print("Parsed CARGONT structure")
    print(p[3])


def p_SALNT(p):
    'SALNT : SALARIO DOSPUNTOS FLOAT'
    print("Parsed SALNT structure")
    print(p[3])


def p_ACT(p):
    'ACT : ACTIVO DOSPUNTOS BOOLEAN'
    print("Parsed ACT structure")
    print(p[3])


def p_FE_CONT(p):
    'FE_CONT : FECHA_CONTRATACION DOSPUNTOS DATE'
    print("Parsed FE_CONT structure")
    print(p[3])

def p_contenido_V(p):
    'V : VERSION DOSPUNTOS VERSIONE'
    print("Parsed VERSION structure")
    print(p[3])


def p_contenido_FD(p):
    'FD : FIRMA_DIGITAL DOSPUNTOS STRING'
    print("Parsed Firma Digital structure")
    print(p[3])


def p_PROYECTOSNT(p):
    '''PROYECTOSNT : PROYECTOS DOSPUNTOS ICORCHETE PROYECTO_R DCORCHETE
                   | PROYECTOS DOSPUNTOS ICORCHETE ILLAVE DLLAVE DCORCHETE
                   | PROYECTOS DOSPUNTOS NULL'''

def p_PROYECTO_R(p):
    '''PROYECTO_R : ILLAVE PROYECTONT DLLAVE
                  | ILLAVE PROYECTONT DLLAVE COMA PROYECTO_R
                  '''
def p_PROYECTONT(p):
    '''PROYECTONT : NAME2 COMA ESTADO COMA FE_IN COMA FE_FIN
                  | NAME2 COMA FE_IN COMA FE_FIN
                  | NAME2 COMA ESTADO COMA FE_IN
                  | NAME2 COMA FE_IN'''
    
def p_ESTADO(p):
    '''ESTADO : ESTADOO DOSPUNTOS TO_DO
              | ESTADOO DOSPUNTOS INPROGRESS
              | ESTADOO DOSPUNTOS CANCELED
              | ESTADOO DOSPUNTOS DONE
              | ESTADOO DOSPUNTOS ON_HOLD
              | ESTADOO DOSPUNTOS NULL
              '''
    print(p[3])
    tope = proyectoscola[-1]
    nuevo_tope = tope + 'Estado :' + str(p[3])
    proyectoscola[-1] = nuevo_tope

def p_FE_IN(p):
    '''FE_IN : FECHA_INICIO DOSPUNTOS DATE'''
    print('parsed FECHA FIN')
    print(p[3])
    tope = proyectoscola[-1]
    nuevo_tope = tope + 'FE_Inicio :' + str(p[3])
    proyectoscola[-1] = nuevo_tope

def p_FE_FIN(p):
    '''FE_FIN : FECHA_FIN DOSPUNTOS DATE
              | FECHA_FIN DOSPUNTOS NULL'''
    print('parsed FECHA FIN')
    print(p[3])
    tope = proyectoscola[-1]
    nuevo_tope = tope + 'FE_Fin :' + str(p[3])
    proyectoscola[-1] = nuevo_tope

# Manejo de errores de sintaxis
def p_error(p):
    if p:
        pos = p.lexpos
        line_count = 1
        column_count = 1
        for i, char in enumerate(lexer.lexdata[:pos]):
            if char == '\n':
                line_count += 1
                column_count = 1
            else:
                column_count += 1
        print(f"Se ha detectado un error en el token: {p.value}, Parseando la estructura: {p.type}, linea: {line_count}")
    else:
        print("Se ha detenido el analisis")

# Construcción del parser
parser = yacc.yacc()

print(f"Bienvenido al Analizador léxico de Automatas Infinitos CREW.")

def mostrar_menu():
    print("Menú de opciones")
    print("1. Realizar el análisis léxico de forma manual")
    print("2. Analizar un archivo.json específico")
    print("3. Salir")


def analizar_archivo(ruta_archivo):
    carpeta = os.path.dirname(os.path.abspath(__file__))
    nombre_archivo = os.path.basename(ruta_archivo)
    nombre_archivo = nombre_archivo + '.html'
    os.makedirs(carpeta, exist_ok=True)
    global ruta_completa
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    with open(ruta_completa, 'w') as archivo:
        archivo.write('<html>')
    try:
        with open(ruta_archivo, "r") as file:
            result = file.read()
            parser.parse(result)
            while True:
                tok = parser.parse()
                if not tok:
                    break
    except FileNotFoundError:
        print(f"No se pudo encontrar el archivo en la ruta: {ruta_archivo}")

def analizar_entrada_manual(data):
    parser.parse(data, lexer = lexer)
    while True:
        tok = parser.parse()
        if not tok:
            break

# Funciones GUI
def analizar_entrada_manual_gui():
    input_text = entry_manual.get("1.0", "1.end")
    nombre_archivo = input_text
    carpeta = os.path.dirname(os.path.abspath(__file__))
    nombre_archivo = nombre_archivo + '.html'
    os.makedirs(carpeta, exist_ok=True)
    global ruta_completa
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    input_text = entry_manual.get("2.0", tk.END)
    data = input_text
    analizar_entrada_manual(data)
    messagebox.showinfo("Análisis completado", "Análisis manual completado exitosamente.")

def analizar_archivo_gui():
    ruta_archivo = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    if ruta_archivo:
        analizar_archivo(ruta_archivo)
        messagebox.showinfo("Análisis completado", "Análisis de archivo completado exitosamente.")
    else:
        messagebox.showwarning("Archivo no seleccionado", "No se ha seleccionado ningún archivo.")

# Configuración de la GUI
root = tk.Tk()
root.title("Analizador Léxico")

frame_manual = tk.Frame(root)
frame_manual.pack(padx=10, pady=10)

label_manual = tk.Label(frame_manual, text="Ingrese el texto a analizar:")
label_manual.pack()

entry_manual = tk.Text(frame_manual, height=10, width=50)
entry_manual.pack()

button_manual = tk.Button(frame_manual, text="Analizar manualmente", command=analizar_entrada_manual_gui)
button_manual.pack(pady=5)

frame_archivo = tk.Frame(root)
frame_archivo.pack(padx=10, pady=10)

button_archivo = tk.Button(frame_archivo, text="Seleccionar y analizar archivo .json", command=analizar_archivo_gui)
button_archivo.pack(pady=5)

root.mainloop()