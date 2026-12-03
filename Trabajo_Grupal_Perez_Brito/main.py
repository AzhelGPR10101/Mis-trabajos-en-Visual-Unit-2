import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from Controlador.ControladorRestaurante import ControladorRestaurante
from Modelo.Restaurante import Restaurante
from Vista.VistaRestaurante import VistaRestaurante

CARPETA = Path(__file__).parent

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setStyleSheet((CARPETA / "estilo.qss").read_text(encoding="utf-8"))

restaurante = Restaurante(str(CARPETA / "platos.txt"), str(CARPETA / "pedidos.txt"))
vista = VistaRestaurante()
controlador = ControladorRestaurante(restaurante, vista)

vista.show()
sys.exit(app.exec())