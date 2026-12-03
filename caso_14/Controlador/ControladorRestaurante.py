class ControladorRestaurante:
    CAMPOS_PLATO = {"nombre": "txt_nombre_plato", "precio": "txt_precio",
                    "porciones": "txt_porciones"}
    CAMPOS_PEDIDO = {"código": "txt_codigo_plato", "mesa": "txt_mesa",
                    "cantidad": "txt_cantidad", "porciones": "txt_cantidad"}
    CAMPOS_ANULAR = {"pedido": "txt_numero_pedido"}
    CAMPOS_BUSQUEDA = {"nombre": "txt_buscar"}

    def __init__(self, restaurante, vista):
        self.restaurante = restaurante
        self.vista = vista

        self.vista.btn_registrar_plato.clicked.connect(self.registrar_plato)
        self.vista.btn_registrar_pedido.clicked.connect(self.registrar_pedido)
        self.vista.btn_anular.clicked.connect(self.anular_pedido)
        self.vista.btn_buscar.clicked.connect(self.buscar_por_nombre)
        self.vista.txt_buscar.returnPressed.connect(self.buscar_por_nombre)
        self.vista.btn_todos.clicked.connect(self.mostrar_todos)
        self.vista.btn_salir.clicked.connect(self.salir)

        self.actualizar_todo()

    def convertir_entero(self, texto, etiqueta):
        try:
            return int(texto)
        except ValueError:
            raise ValueError(f"Error: {etiqueta} debe ser un número entero.")

    def convertir_decimal(self, texto, etiqueta):
        try:
            return float(texto.replace(",", "."))
        except ValueError:
            raise ValueError(f"Error: {etiqueta} debe ser un número válido.")

    def registrar_plato(self):
        try:
            nombre, precio, porciones = self.vista.datos_plato()
            plato = self.restaurante.registrar_plato(
                nombre,
                self.convertir_decimal(precio, "el precio"),
                self.convertir_entero(porciones, "las porciones"),
            )
        except ValueError as error:
            self.fallo(error, self.CAMPOS_PLATO)
            return
        self.vista.marcar_errores([])
        self.vista.limpiar_plato()
        self.actualizar_todo()
        self.vista.mostrar_mensaje(f"Plato registrado. Código asignado: {plato.codigo}")

    def buscar_por_nombre(self):
        try:
            texto = self.vista.texto_busqueda()
            encontrados = self.restaurante.buscar_por_nombre(texto)
        except ValueError as error:
            self.fallo(error, self.CAMPOS_BUSQUEDA)
            return
        self.vista.marcar_errores([])
        self.vista.mostrar_platos(encontrados)
        if encontrados:
            self.vista.mostrar_mensaje(f"{len(encontrados)} plato(s) encontrado(s).")
        else:
            self.vista.mostrar_error("No se encontraron platos.")

    def registrar_pedido(self):
        try:
            codigo, mesa, cantidad = self.vista.datos_pedido()
            pedido, plato = self.restaurante.registrar_pedido(
                self.convertir_entero(codigo, "el código"),
                self.convertir_entero(mesa, "la mesa"),
                self.convertir_entero(cantidad, "la cantidad"),
            )
        except ValueError as error:
            self.fallo(error, self.CAMPOS_PEDIDO)
            return
        self.vista.marcar_errores([])
        self.vista.limpiar_pedido()
        self.actualizar_todo()
        self.vista.mostrar_mensaje(
            f"Pedido N.º {pedido.numero} registrado. Total: ${pedido.total:.2f}. "
            f"Quedan {plato.porciones} porciones."
        )

    def anular_pedido(self):
        try:
            numero = self.convertir_entero(self.vista.numero_pedido(), "el número de pedido")
            pedido, plato = self.restaurante.anular_pedido(numero)
        except ValueError as error:
            self.fallo(error, self.CAMPOS_ANULAR)
            return
        self.vista.marcar_errores([])
        self.vista.limpiar_anular()
        self.actualizar_todo()
        self.vista.mostrar_mensaje(
            f"Pedido N.º {pedido.numero} anulado. "
            f"Se devolvieron {pedido.cantidad} porciones al código {plato.codigo}."
        )

    def actualizar_todo(self):
        self.vista.mostrar_platos(self.restaurante.obtener_platos())
        self.vista.mostrar_pedidos(self.restaurante.obtener_pedidos())
        self.vista.mostrar_reporte(self.restaurante.reporte_general())

    def mostrar_todos(self):
        self.vista.limpiar_busqueda()
        self.vista.marcar_errores([])
        self.vista.mostrar_platos(self.restaurante.obtener_platos())

    def salir(self):
        self.restaurante.guardar()
        self.vista.close()

    def marcar(self, error, campos):
        mensaje = str(error).lower()
        self.vista.marcar_errores([c for palabra, c in campos.items() if palabra in mensaje])

    def fallo(self, error, campos):
        self.marcar(error, campos)
        self.vista.mostrar_error(str(error))