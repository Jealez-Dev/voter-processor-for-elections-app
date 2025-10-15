import csv
import random
from random import randint, choice

def generar_cedula():
    return str(randint(1000000000, 9999999999))

def generar_nombre():
    nombres = ["María", "Carlos", "Ana", "Luis", "Sofía", "José", "Laura", "Juan", "Patricia", "Miguel"]
    apellidos = ["González", "López", "Martínez", "Ramírez", "Pérez", "Rodríguez", "Sánchez", "Díaz", "Torres"]
    return f"{choice(nombres)} {choice(apellidos)}"

def generar_direccion():
    calles = ["Calle", "Carrera", "Avenida", "Diagonal"]
    return f"{choice(calles)} {randint(1, 150)} #{randint(1, 50)}-{randint(1, 100)}"

def generar_telefono():
    return f"3{randint(10, 99)}{randint(1000000, 9999999)}"

for i in range(1, 11):
    with open(f'datos_{i}.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Cedula", "Nombre", "Direccion", "Telefono", "CDV", "voto"])
        for _ in range(10):  # 10 registros por archivo
            writer.writerow([
                generar_cedula(),
                generar_nombre(),
                generar_direccion(),
                generar_telefono(),
                randint(100, 999),
                choice(['si', 'no'])
            ])