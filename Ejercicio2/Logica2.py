import tkinter as tk
from math import pi
#Clases de las figuras geometricas
class Cilindro:
    def __init__(self,radio,altura):
        self.radio = radio
        self.altura = altura

    def calcular_area(self):
        area = (2 * pi * self.radio**2) + (2 * pi * self.radio * self.altura)
        return round(area,2)

    def calcular_volumen(self):
        volumen = pi*(self.radio**2)*self.altura
        return round(volumen,2)


class Esfera:
    def __init__(self,radio):
        self.radio = radio

    def calcular_area(self):
        area = 4*pi*(self.radio**2)
        return round(area,2)

    def calcular_volumen(self):
        volumen = (4/3)*pi*(self.radio**3)
        return round(volumen,2)

class Piramide:
    def __init__(self,base,altura,apotema):
        self.base = base
        self.altura = altura
        self.apotema = apotema

    def calcular_area(self):
        area = (self.base**2) + (2 * self.base * self.apotema)
        return round(area,2)

    def calcular_volumen(self):
        volumen = (self.base**2 * self.altura) / 3
        return round(volumen,2)

#Verificar entradas    
def comprobar_entrada(entradas,mensaje_error):
    if any(v.strip() == "" for v in entradas):
        mensaje_error.config(text="Por favor llene los campos!")
        return None
    entradas_bien = []
    for v in entradas:
        try:
            x = float(v)
        except ValueError:
            mensaje_error.config(text="Por favor ingrese numeros válidos!")
            return None
        
        entradas_bien.append(x)
    mensaje_error.config(text="")
    return entradas_bien





#Para no repetirme
def crear_ventana(dimensiones,nombre):
    ventana = tk.Toplevel(root)
    ventana.geometry(dimensiones)
    ventana.title(nombre)
    return ventana


def abrir_esfera():
    ventana = crear_ventana("500x300", "Calculo de la esfera")

    tk.Label(ventana,text="Ingrese el radio de la esfera en cm:").grid(row=1, column=0, pady=20)

    entrada1 = tk.Entry(ventana)

    entrada1.grid(row=1, column=1)

    mensaje_error = tk.Label(ventana, text="", fg="red")
    mensaje_error.grid(row=4, column=1)

    resultado_area = tk.Label(ventana, text="")
    resultado_area.grid(row=2, column=1)

    resultado_volumen = tk.Label(ventana, text="")
    resultado_volumen.grid(row=3, column=1)

    def calcular():
        entrada = [entrada1.get()]

        entradas_validas = comprobar_entrada(entrada,mensaje_error)

        if entradas_validas is None:
            return

        radio = entradas_validas[0]

        esfera = Esfera(radio)

        area = esfera.calcular_area()
        volumen = esfera.calcular_volumen()

        resultado_area.config(text=f"El area es: {area} cm²")

        resultado_volumen.config(text=f"El volumen es: {volumen} cm³")

    tk.Button(ventana,text="Calcular area y volumen",command=calcular).grid(row=3, column=0, pady=20)
    


    



def abrir_piramide():
    ventana = crear_ventana("500x300", "Calculo de la piramide")

    tk.Label(ventana,text="Ingrese la base de la pirámide en cm:").grid(row=1, column=0, pady=20)
    tk.Label(ventana,text="Ingrese la altura de la pirámide en cm:").grid(row=2, column=0, pady=20)
    tk.Label(ventana,text="Ingrese el apotéma de la pirámide en cm:").grid(row=3, column=0, pady=20)

    entrada1 = tk.Entry(ventana)
    entrada2 = tk.Entry(ventana)
    entrada3 = tk.Entry(ventana)

    entrada1.grid(row=1, column=1)
    entrada2.grid(row=2, column=1)
    entrada3.grid(row=3, column=1)

    mensaje_error = tk.Label(ventana, text="", fg="red")
    mensaje_error.grid(row=5, column=1)

    resultado_area = tk.Label(ventana, text="")
    resultado_area.grid(row=4, column=1)

    resultado_volumen = tk.Label(ventana, text="")
    resultado_volumen.grid(row=5, column=1)

    def calcular():
        entradas = [entrada1.get(), entrada2.get(),entrada3.get()]

        entradas_validas = comprobar_entrada(entradas,mensaje_error)

        if entradas_validas is None:
            return

        base = entradas_validas[0]
        altura = entradas_validas[1]
        apotema = entradas_validas[2]

        piramide = Piramide(base,altura,apotema)

        area = piramide.calcular_area()
        volumen = piramide.calcular_volumen()

        resultado_area.config(text=f"Área: {area} cm²")

        resultado_volumen.config(text=f"Volumen: {volumen} cm³")

    tk.Button(ventana,text="Calcular area y volumen",command=calcular).grid(row=4, column=0, pady=20)
    

def abrir_cilindro():
    ventana = crear_ventana("500x300", "Calculo del cilindro")

    tk.Label(ventana,text="Ingrese el radio del cilindro en cm:").grid(row=1, column=0, pady=20)
    tk.Label(ventana,text="Ingrese la altura del cilindro en cm:").grid(row=2, column=0, pady=20)

    entrada1 = tk.Entry(ventana)
    entrada2 = tk.Entry(ventana)

    entrada1.grid(row=1, column=1)
    entrada2.grid(row=2, column=1)

    mensaje_error = tk.Label(ventana, text="", fg="red")
    mensaje_error.grid(row=5, column=1)

    resultado_area = tk.Label(ventana, text="")
    resultado_area.grid(row=3, column=1)

    resultado_volumen = tk.Label(ventana, text="")
    resultado_volumen.grid(row=4, column=1)

    def calcular():
        entradas = [entrada1.get(), entrada2.get()]

        entradas_validas = comprobar_entrada(entradas,mensaje_error)

        if entradas_validas is None:
            return

        radio = entradas_validas[0]
        altura = entradas_validas[1]

        cilindro = Cilindro(radio, altura)

        area = cilindro.calcular_area()
        volumen = cilindro.calcular_volumen()

        resultado_area.config(text=f"Área: {area} cm²")

        resultado_volumen.config(text=f"Volumen: {volumen} cm³")

    tk.Button(ventana,text="Calcular area y volumen",command=calcular).grid(row=3, column=0, pady=20)
    

#Correcta inicialización
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("350x300")
    root.title("Portal de figuras")
    
    #Botones del root
    tk.Button(root,text="Calcular área y volumen de la esfera",command=abrir_esfera).grid(row=1,column=0,pady=20)
    tk.Button(root,text="Calcular área y volumen de la pirámide",command=abrir_piramide).grid(row=2,column=0,pady=20)
    tk.Button(root,text="Calcular área y volumen del cilindro",command=abrir_cilindro).grid(row=3,column=0,pady=20)

    root.grid_columnconfigure(0, weight=1)
    root.mainloop()

