# pylint: disable=no-name-in-module
import sys
import csv
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "vista.ui"), self)
        self.boton_guardar.clicked.connect(self.guardarDatos)
        self.boton_eliminar.clicked.connect(self.limpiarCampos)

    def guardarDatos(self):
        genero = (
            "Femenino"
            if self.RBfemenino.isChecked()
            else "Masculino"
            if self.BTmasculino.isChecked()
            else ""
        )
        datos = [
            self.txtNombre.text().strip(),
            self.txtApellido.text().strip(),
            self.txtCedula.text().strip(),
            self.txtCorreo.text().strip(),
            self.txtDireccion.text().strip(),
            self.Cbcuenta.currentText(),
            genero,
        ]
        if not all(datos) or self.Cbcuenta.currentIndex() == 0:
            QMessageBox.warning(self, "Error", "Complete todos los campos.")
            return
        with open(CARPETA / "personas.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(datos)
        QMessageBox.information(self, "Éxito", "Datos guardados.")
        self.limpiarCampos()

    def limpiarCampos(self):
        for c in (
            self.txtNombre,
            self.txtApellido,
            self.txtCedula,
            self.txtCorreo,
            self.txtDireccion,
        ):
            c.clear()
        self.Cbcuenta.setCurrentIndex(0)
        for r in (self.RBfemenino, self.BTmasculino):
            r.setAutoExclusive(False)
            r.setChecked(False)
            r.setAutoExclusive(True)


app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())
