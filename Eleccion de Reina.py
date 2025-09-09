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
        total = sum(c.promedio() for c in self.calificacion)
        return total / len(self.calificacion)

    def mostrar_info(self):
        return f"{self.codigo} - {self.nombre} ({self.municipio})"

class Jurado:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def calificar(self, candidata, cultura, proyeccion, entrevista):
        return Calificacion(self, candidata, cultura, proyeccion, entrevista)

class Calificacion:
    def __init__(self, jurado, candidata, cultura, proyeccion, entrevista):
        self.jurado = jurado
        self.cultura = cultura
        self.proyeccion = proyeccion
        self.entrevista = entrevista
        self.candidata = candidata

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

    def obtener_puntaje(self, candidata):
        return candidata.puntaje_final()

    def ranking(self):
        candidatas_ordanadas = self.candidatas[:]
        candidatas_ordanadas.sort(key=self.obtener_puntaje, reverse=True)
        return candidatas_ordanadas

    def guardar(self, archivo="concurso.txt"):
        with open(archivo, "w", encoding="utf-8") as f:
            for candidata in self.candidatas:
                f.write(f"CANDIDATA|{candidata.codigo}|{candidata.nombre}|{candidata.edad}|{candidata.institucion}|{candidata.municipio}|{candidata.puntaje_final()}\n")
            for jurado in self.jurados:
                f.write(f"JURADO|{jurado.nombre}|{jurado.especialidad}\n")

    def cargar(self, archivo="concurso.txt"):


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
