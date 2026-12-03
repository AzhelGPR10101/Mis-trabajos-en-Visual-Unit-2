from pathlib import Path

from PyQt6.QtGui import QIntValidator, QPixmap
from PyQt6.QtWidgets import (QAbstractItemView, QHeaderView, QMainWindow,
                             QTableWidgetItem)
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent
CAMPOS = ("txt_nombre_plato", "txt_precio", "txt_porciones", "txt_codigo_plato",
          "txt_mesa", "txt_cantidad", "txt_numero_pedido", "txt_buscar")


class VistaRestaurante(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_restaurante.ui"), self)

        logo = CARPETA / "logo.png"
        if logo.exists():
            self.lbl_logo.setPixmap(QPixmap(str(logo)))
            self.lbl_logo.setScaledContents(True)

        for nombre in ("txt_codigo_plato", "txt_mesa", "txt_cantidad", "txt_numero_pedido"):
            getattr(self, nombre).setValidator(QIntValidator(0, 999999))

        for tabla in (self.tabla_platos, self.tabla_pedidos):
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            tabla.verticalHeader().setVisible(False)
            tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)