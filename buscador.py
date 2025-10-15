import os
import csv

def buscar_cedula(id):
    results = []
    for archivo in os.listdir("data"):
        if archivo.endswith(".csv"):
            ruta = os.path.join("data", archivo)

            try:
                with open(ruta, 'r') as file:
                    info = csv.DictReader(file)
                    for ids in info:
                        if ids['Cedula'] == id:
                            ids['Movilizador'] = os.path.splitext(archivo)[0]
                            results.append(ids)
                            break

            except Exception as e:
                print("Error")

    return results