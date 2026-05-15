import tkinter as tk
from statistics import stdev

#Clase de tkinter
class AppNotas:
    def __init__(self,root):
        self.root = root
        self.root.title("Notas estudiante")
        self.root.geometry("500x300")
        self.root.maxsize(500,300)
        self.root.minsize(500,300)

        self.crear_labels()
        self.crear_botones()
        self.crear_resultados()
    #Funciones para crear la interfaz y se ejecuta nadamás de crea el objeto
    def crear_botones(self):
        argumentos_botones = [("Ver notas",self.mostrar_notas,5), ("Mostrar promedio", self.promedio, 7),
            ("Ver nota menor", self.nota_menor, 9),("Ver nota mayor",self.nota_mayor,10), ("Ver desviacion estandar", self.desviacion_estandar, 11)
        ]
        for texto,comando,fila in argumentos_botones:
            tk.Button(self.root,text=texto,command=comando).grid(row=fila,column=0)
    def crear_labels(self):
        texto = [
            "Primera nota: ", "Segunda nota: ", "Tercera nota: ",
            "Cuarta nota: ", "Quinta nota: "
        ]
        self.entradas = []
        for i,e in enumerate(texto):
            tk.Label(self.root,text=e).grid(row=i,column=0)
  
            entrada = tk.Entry(self.root)
            entrada.grid(row=i,column=1)
            self.entradas.append(entrada)


  
    def crear_resultados(self):
        self.resultado_error = tk.Label(self.root,text="",fg="red")
        self.resultado_notas = tk.Label(self.root,text="")
        self.resultado_promedio = tk.Label(self.root,text="")
        self.resultado_nota_mayor = tk.Label(self.root,text="")
        self.resultado_nota_menor = tk.Label(self.root,text="")
        self.resultado_desviacion_estandar = tk.Label(self.root,text="")
        
        self.resultado_error.grid(row=5,column=1,columnspan=2)
        self.resultado_notas.grid(row=5,column=1,columnspan=2)
        self.resultado_promedio.grid(row=7,column=1,columnspan=2)
        self.resultado_nota_mayor.grid(row=10,column=1,columnspan=2)
        self.resultado_nota_menor.grid(row=9,column=1,columnspan=2)
        self.resultado_desviacion_estandar.grid(row=11,column=1,columnspan=2)


    def validar_nota(self):
        valores = [e.get() for e in self.entradas]
        if any(v.strip() == "" for v in valores):
            self.resultado_error.config(text="Por favor ingresar numeros!")
            return None
        
        notas = []
        for v in valores:
            try:
                x = float(v)
            except ValueError:
                self.resultado_error.config(text="Por favor ingresar numeros validos!",fg="red")
                return None
            
            if not(0<= x <= 5):
                self.resultado_error.config(text="Por favor, numeros del 1-5")
                return None
            notas.append(x)
        self.resultado_error.config(text="")
        return notas
    #Funciones de la logica
    def mostrar_notas(self):
        notas = self.validar_nota()
        if notas is None:
            return
        self.resultado_notas.config(text=f"Sus notas son: {notas}")
    def promedio(self):
        notas = self.validar_nota()
        if notas is None:
            return
        prom = sum(notas)/len(notas)
        self.resultado_promedio.config(text=f"Su promedio es: {prom:.2f}")
    def nota_menor(self):
        notas = self.validar_nota()
        if notas is None:
            return
        self.resultado_nota_menor.config(text=f"Su nota menor es: {min(notas)}")
    def nota_mayor(self):
        notas = self.validar_nota()
        if notas is None:
            return
        self.resultado_nota_mayor.config(text=f"Su nota mayor es: {max(notas)}")
    def desviacion_estandar(self):
        notas = self.validar_nota()
        if notas is None:
            return
        de = stdev(notas)
        self.resultado_desviacion_estandar.config(text=f"La desviacion estandar es: {de:.2f}")



#Logica de los cálculos




if __name__ == "__main__":
    root = tk.Tk()
    app = AppNotas(root)
    root.mainloop()
