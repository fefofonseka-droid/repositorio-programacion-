mport tkinter as tk                #Importar lienzo de Libreria Tkinter
ventana = tk.Tk()                   #Trayendo Libreria de Tkinter
ventana.title("Mi Calculadora")                                      #Nombre Titulo
ventana.resizable(True,True)                                         #Maximizar & Minimizar ventana.
entrada= tk.Entry(ventana,font=("Arial",20),justify="right",width=15)#Definiendo tipologia & tamaño.
entrada.grid(row=0, column=0, columnspan=4, pady=10)#Definiendo tamaño pantalla resultado.
numero_uno = None
operacion= None
def escribir(valor):
    entrada.insert(tk.END,valor)
numeros=[
    ("7",1,0),
    ("8",1,1),
    ("9",1,2),
    ("4",2,0),
    ("5",2,1),
    ("6",2,2),
    ("1",3,0),
    ("2",3,1),
    ("3",3,2),
    ("0",4,0),
]
for(texto,fila,columna) in numeros:
    tk.Button(
        ventana,
        text=texto,
        width=5,
        height=2,
        font=("Arial",16),
        command=lambda x = texto:escribir(x)
        ).grid(row=fila,column=columna,padx=5, pady=5)
 
 
 
 
 
 
 
 
 
 
 
 
 
ventana.mainloop()
