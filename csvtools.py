import os
import pandas as pd

def reescribir(movilizador, cedula):
    rutaMovi = os.path.join("data", f"{movilizador}.csv")

    datos = pd.read_csv(rutaMovi)
    datos['Cedula'] = datos['Cedula'].astype(str).str.strip()

    datos.loc[datos['Cedula'] == cedula, 'voto'] = 'si'

    datos.to_csv(rutaMovi, index=False)

def contarNoVotantes():

    lista = []

    contador_no = 0
    contador_si = 0

    for archivo in os.listdir("data"):
        if archivo.endswith(".csv"):
            ruta = os.path.join("data", archivo)

            datos = pd.read_csv(ruta)
            if 'voto' in datos.columns:
                contador_no += (datos['voto']=='no').sum()
                contador_si += (datos['voto']=='si').sum()

    lista.append(contador_no)
    lista.append(contador_si)

    return lista

def CSVtoExcel():
    for archivo in os.listdir("data"):
        if archivo.endswith(".csv"):
            ruta = os.path.join("data", archivo)
            datos = pd.read_csv(ruta)
            datos['Cedula'] = datos['Cedula'].astype(str).str.strip()
            datos.to_excel(f'excels/{archivo}.xlsx', index=False)