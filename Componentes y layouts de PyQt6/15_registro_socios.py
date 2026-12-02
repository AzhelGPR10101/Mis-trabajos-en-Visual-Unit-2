# pylint: disable=no-name-in-module
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("REGISTRO DE SOCIOS")
ventana.resize(750, 650)
contenedor = QWidget()
columna = QVBoxLayout()
lhorizontal = QHBoxLayout()
fila_genero = QHBoxLayout()

lbl_titulo = QLabel("SISTEMA DE REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()
txt_cedula = QLineEdit()
txt_nombre = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)
txt_celular = QLineEdit()
formulario.addRow(QLabel("Cedula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Celular:"), txt_celular)
formulario.QComboBox = QComboBox()
formulario.QComboBox.addItems(
    ["Seleccionar Opciones", "Ahorros", "Corriente", "nómina", "inversión"]
)
formulario.addRow(QLabel("Tipo de cuenta:"), formulario.QComboBox)
formulario.addRow(QLabel("Género:"), fila_genero)
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chk_terminos = QCheckBox("Acepto los términos y condiciones")
tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(
    [
        "  Cedula  ",
        "  Nombre  ",
        "  Dirección  ",
        "  Celular  ",
        "  Tipo de cuenta  ",
        "  Género  ",
    ]
)
lbl_total = QLabel("Socios registrados: 0")


def guardar():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    celular = txt_celular.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = formulario.QComboBox.currentText()

    if not validar_cedula(cedula):
        QMessageBox.critical(ventana, "Error", "La cédula no es válida.")
        return

    if not rb_masculino.isChecked() and not rb_femenino.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Seleccione un género.")
        return
    if not chk_terminos.isChecked():
        QMessageBox.warning(
            ventana, "Advertencia", "Debe aceptar los términos y condiciones."
        )
        return

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"

    terminos = "Sí" if chk_terminos.isChecked() else "No"

    QMessageBox.information(
        ventana,
        "Información",
        f"Datos guardados:\nCedula: {cedula}\nNombre: {nombre}\nCelular: {celular}\nDirección: {direccion}\nTipo de cuenta: {tipo_cuenta}\nGénero: {genero}\nTérminos: {terminos}",
    )

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(direccion))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 5, QTableWidgetItem(genero))
    lbl_total.setText(f"Socios registrados: {tabla.rowCount()}")


def limpiar():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    txt_celular.clear()
    formulario.QComboBox.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    chk_terminos.setChecked(False)
    QMessageBox.warning(ventana, "Advertencia", "Todos los campos han sido limpiados.")


def validar_cedula(cedula):
    if len(cedula) != 10 or not cedula.isdigit():
        return False
    return True


def eliminar():
    fila_seleccionada = tabla.currentRow()
    if fila_seleccionada >= 0:
        tabla.removeRow(fila_seleccionada)
        QMessageBox.information(
            ventana, "Información", "Socio eliminado correctamente."
        )
    else:
        QMessageBox.warning(
            ventana, "Advertencia", "Seleccione un socio para eliminar."
        )


lhorizontal.btn_guardar = QPushButton("Guardar socio")
lhorizontal.btn_guardar.clicked.connect(guardar)
lhorizontal.addWidget(lhorizontal.btn_guardar)

lhorizontal.btn_limpiar = QPushButton("Limpiar formulario")
lhorizontal.btn_limpiar.clicked.connect(limpiar)
lhorizontal.addWidget(lhorizontal.btn_limpiar)

lhorizontal.btn_eliminar = QPushButton("Eliminar socio")
lhorizontal.btn_eliminar.clicked.connect(eliminar)
lhorizontal.addWidget(lhorizontal.btn_eliminar)

columna.addLayout(formulario)
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
columna.addWidget(chk_terminos)
columna.addLayout(lhorizontal)
columna.addWidget(tabla)
columna.addWidget(lbl_total)


# ================================================
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
