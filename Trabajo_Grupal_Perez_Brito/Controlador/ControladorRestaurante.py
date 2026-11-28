class ControladorRestaurante:
    def __init__(self, restaurante, vista):
        self.restaurante = restaurante
        self.vista = vista

    def ejecutar(self):
        salir = False
        while not salir:
            self.vista.mostrar_menu()
            opcion = self.vista.pedir_opcion()
            try:
                if opcion == "1":
                    self.registrar_plato()
                elif opcion == "2":
                    self.vista.mostrar_platos(self.restaurante.obtener_platos())
                elif opcion == "3":
                    self.registrar_pedido()
                elif opcion == "4":
                    self.buscar_por_nombre()
                elif opcion == "5":
                    self.anular_pedido()
                elif opcion == "6":
                    self.vista.mostrar_pedidos(self.restaurante.obtener_pedidos())
                elif opcion == "7":
                    self.vista.mostrar_reporte(self.restaurante.reporte_general())
                elif opcion == "8":
                    self.restaurante.guardar()
                    self.vista.mostrar_mensaje("Datos guardados. Hasta luego.")
                    salir = True
                else:
                    self.vista.mostrar_error("Error: opción no válida.")
            except ValueError as error:
                self.vista.mostrar_error(str(error))

    def convertir_entero(self, texto):
        try:
            return int(texto)
        except ValueError:
            raise ValueError("Error: debe ingresar un número entero.")

    def convertir_decimal(self, texto):
        try:
            return float(texto)
        except ValueError:
            raise ValueError("Error: debe ingresar un número válido.")

    def registrar_plato(self):
        nombre, precio, porciones = self.vista.pedir_datos_plato()
        plato = self.restaurante.registrar_plato(
            nombre, self.convertir_decimal(precio), self.convertir_entero(porciones)
        )
        self.vista.mostrar_mensaje(f"Plato registrado. Código asignado: {plato.codigo}")

    def buscar_por_nombre(self):
        texto = self.vista.pedir_texto_busqueda()
        encontrados = self.restaurante.buscar_por_nombre(texto)
        if encontrados:
            self.vista.mostrar_platos(encontrados)
        else:
            self.vista.mostrar_mensaje("No se encontraron platos.")

    def registrar_pedido(self):
        codigo, mesa, cantidad = self.vista.pedir_datos_pedido()
        pedido, plato = self.restaurante.registrar_pedido(
            self.convertir_entero(codigo),
            self.convertir_entero(mesa),
            self.convertir_entero(cantidad),
        )
        self.vista.mostrar_mensaje(
            f"Pedido N.º {pedido.numero} registrado. Total: ${pedido.total:.2f}. "
            f"Quedan {plato.porciones} porciones."
        )

    def anular_pedido(self):
        numero = self.convertir_entero(self.vista.pedir_numero_pedido())
        pedido, plato = self.restaurante.anular_pedido(numero)
        self.vista.mostrar_mensaje(
            f"Pedido N.º {pedido.numero} anulado. "
            f"Se devolvieron {pedido.cantidad} porciones al código {plato.codigo}."
        )
