from Controlador.ControladorRestaurante import ControladorRestaurante
from Modelo.Restaurante import Restaurante
from Vista.VistaRestaurante import VistaCompacta, VistaRestaurante


def main():
    restaurante = Restaurante()
    vista = VistaRestaurante()
    controlador = ControladorRestaurante(restaurante, vista)
    controlador.ejecutar()


if __name__ == "__main__":
    main()