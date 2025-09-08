import csv
import tkinter as tk

class Candidata:
    def __init__(self, codigo, nombre, edad, institucion, municipio):
        self.codigo = codigo
        self.nombre = nombre
        self.edad = edad
        self.institucion = institucion
        self.municipio = municipio
        self.calificacion = []

    def agregar_calificacion(self, calificacion):
        self.calificacion.append(calificacion)

    def puntaje_final(self):
        if not self.calificacion:
            return 0
        return sum(c.promedio() for c in self.calificacion) / len(self.calificacion)

class Jurado:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

class Calificacion:
    def __init__(self, jurado, cultura, proyeccion, entrevista):
        self.jurado = jurado
        self.cultura = float(cultura)
        self.proyeccion = float(proyeccion)
        self.entrevista = float(entrevista)

    def promedio(self):
        return (self.cultura + self.proyeccion + self.entrevista) / 3

class Concurso:
    def __init__(self):
        self.candidatas = []
        self.jurados = []

    def agregar_candidata(self, candidata):
        self.candidatas.append(candidata)

    def agregar_jurado(self, jurado):
        self.jurados.append(jurado)

    def ranking(self):
        return sorted(self.candidatas, key=lambda c: c.puntaje_final())

    def guardar(self, archivo="concurso.csv"):
        with open(archivo, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["codigo", "nombre", "edad", "institucion", "municipio", "puntaje"])
            for c in self.candidatas:
                writer.writerow(c.codigo, c.nombre, c.edad, c.institucion, c.municipio, c.puntaje_final())

    def cargar(self, archivo="concurso.csv"):
        self.candidatas.clear()
        try:
            with (open(archivo, "r", encoding="utf-8") as f):
                reader = csv.DictReader(f)
                for row in reader:
                    c = Candidata(row["codigo"], row["nombre"], row["edad"], row["institucion"], row["municipio"])
                    self.candidatas.append(c)
        except FileNotFoundError:
            pass

ventana = tk.Tk()
ventana.title("Concurso")
ventana.geometry("900x300")

boton =tk.Button(ventana, text="Registrar Candidata", command=registrar_candidata)
boton.pack(pady=5)

boton =tk.Button(ventana, text="Registrar Jurado", command=registar_jurado)
boton.pack(pady=5)

boton =tk.Button(ventana, text="Registrar Calificaciones", command=registar_calificaciones)
boton.pack(pady=5)

boton =tk.Button(ventana, text="Calcular puntaje", command=calcular_puntaje)
boton.pack(pady=5)

boton =tk.Button(ventana, text="Guardar", command=guardar)
boton.pack(pady=5)

boton =tk.Button(ventana, text="Cargar datos", command=cargar_datos)
boton.pack(pady=5)

self.






