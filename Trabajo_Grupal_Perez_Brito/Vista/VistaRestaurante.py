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

    # ---------- leer lo escrito ----------
    def datos_plato(self):
        return (self.txt_nombre_plato.text(), self.txt_precio.text(),
                self.txt_porciones.text())

    def datos_pedido(self):
        return (self.txt_codigo_plato.text(), self.txt_mesa.text(),
                self.txt_cantidad.text())

    def numero_pedido(self):
        return self.txt_numero_pedido.text()

    def texto_busqueda(self):
        return self.txt_buscar.text()

    # ---------- limpiar ----------
    def limpiar_plato(self):
        for caja in (self.txt_nombre_plato, self.txt_precio, self.txt_porciones):
            caja.clear()

    def limpiar_pedido(self):
        for caja in (self.txt_codigo_plato, self.txt_mesa, self.txt_cantidad):
            caja.clear()

    def limpiar_anular(self):
        self.txt_numero_pedido.clear()

    def limpiar_busqueda(self):
        self.txt_buscar.clear()

    # ---------- mostrar ----------
    def mostrar_platos(self, platos):
        self.tabla_platos.setRowCount(0)
        for p in platos:
            self._agregar_fila(self.tabla_platos,
                               [p.codigo, p.nombre, f"${p.precio:.2f}", p.porciones])
        total = len(platos)
        self.lbl_resultados.setText(f"{total} plato" + ("" if total == 1 else "s"))

    def mostrar_pedidos(self, pedidos):
        self.tabla_pedidos.setRowCount(0)
        for p in pedidos:
            self._agregar_fila(self.tabla_pedidos,
                               [p.numero, p.codigo_plato, p.mesa, p.cantidad,
                                f"${p.total:.2f}", p.fecha, p.estado])

    def _agregar_fila(self, tabla, valores):
        fila = tabla.rowCount()
        tabla.insertRow(fila)
        for col, valor in enumerate(valores):
            tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

    def mostrar_reporte(self, r):
        self.lbl_total_platos.setText(str(r["total_platos"]))
        self.lbl_total_porciones.setText(str(r["porciones_disponibles"]))
        self.lbl_activos.setText(str(r["pedidos_activos"]))
        self.lbl_anulados.setText(str(r["pedidos_anulados"]))
        self.lbl_vendido.setText(f"${r['total_vendido']:.2f}")
        nombres = [p.nombre for p in r["bajo_stock"]]
        self.lbl_bajo_stock.setText(", ".join(nombres) if nombres else "Ninguno")

    # ---------- mensajes y errores ----------
    def mostrar_mensaje(self, texto):
        self._estado(texto, False)

    def mostrar_error(self, texto):
        self._estado(texto, True)

    def _estado(self, texto, error):
        self.lbl_estado.setText(texto)
        self._repintar(self.lbl_estado, error)

    def marcar_errores(self, campos):
        for nombre in CAMPOS:
            self._repintar(getattr(self, nombre), nombre in campos)

    def _repintar(self, widget, error):
        widget.setProperty("error", error)
        widget.style().unpolish(widget)
        widget.style().polish(widget)


class VistaCompacta(VistaRestaurante):
    def mostrar_platos(self, platos):
        self.tabla_platos.setRowCount(0)
        for p in platos:
            estado = "[OK]" if p.porciones >= 5 else "[BAJO]"
            self._agregar_fila(self.tabla_platos,
                               [f"{estado} #{p.codigo}", p.nombre,
                                f"${p.precio:.2f}", p.porciones])
        total = len(platos)
        self.lbl_resultados.setText(f"{total} plato" + ("" if total == 1 else "s"))