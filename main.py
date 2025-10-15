import csv
from PyQt5 import QtWidgets, uic
import buscador as b
import csvtools as rcsv

class Ventana(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ventana1.ui", self) # acá se carga la ventana
        self.buscador.returnPressed.connect(self.buscar)
        self.datos.hide()
        self.noFound.hide()
        self.btnEnd.clicked.connect(lambda: self.showDialog())

    def showDialog(self):
        excel = CSVtoExcel()
        excel.exec_()

    def buscar(self):
        self.datos.hide()
        self.control.hide()
        self.alert.hide()
        self.noFound.hide()
        datos = []
        texto = self.buscador.text()
        result = b.buscar_cedula(texto)
        if result:
            self.datos.show() 
            for persona in result:
                self.name.setText(persona['Nombre'])
                self.tlf.setText(persona['Telefono'])
                self.direc.setText(persona['Direccion'])
                self.cdv.setText(persona['CDV'])
                self.movilizador.setText(persona['Movilizador'])

                if persona['voto'] == 'no':
                    self.control.show()
                    self.btnOkey.clicked.connect(lambda: self.yaVoto(texto, persona['Movilizador']))
                    self.btnCancel.clicked.connect(self.noVoto)
                else:
                    self.alert.show()

                datos.append(texto)
                datos.append(persona['Movilizador'])
        else:
            self.noFound.show()
        
        return datos
    
    def yaVoto(self, cedula, movi):
        print(f"Recibido: Cédula: {cedula}, Movilizador: {movi}")
        rcsv.reescribir(movi, cedula)
        self.control.hide()
        self.alert.show()
        dialogoContadores.actualizar()

    def noVoto(self):
        self.datos.hide()

class Contadores(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("contadores.ui", self)
        self.actualizar()
        
    def actualizar(self):
        contadores = rcsv.contarNoVotantes()
        self.contadorSI.setText(str(contadores[1]))
        self.contadorNO.setText(str(contadores[0]))

class CSVtoExcel(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("csvtoexcel.ui", self)
        self.btns.accepted.connect(self.exportarExcel)

    def exportarExcel(self):
        rcsv.CSVtoExcel()

    def salir():
        QtWidgets.QApplication.quit()
        
app = QtWidgets.QApplication([])
ventana = Ventana()
ventana.show()
dialogoContadores = Contadores()
dialogoContadores.show()
app.exec_()