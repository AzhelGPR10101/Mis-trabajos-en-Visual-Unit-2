class VistaRestaurante:
    def mostrar_menu(self):
        print("\n=== Restaurante «Menú del día» ===")
        print("1. Registrar plato")
        print("2. Mostrar platos")
        print("3. Registrar pedido")
        print("4. Buscar por nombre")
        print("5. Anular pedido")
        print("6. Mostrar pedidos")
        print("7. Reporte general")
        print("8. Salir")

    def pedir_opcion(self):
        return input("Seleccione una opción: ").strip()

    def pedir_datos_plato(self):
        nombre = input("Nombre del plato: ")
        precio = input("Precio: ")
        porciones = input("Porciones disponibles: ")
        return nombre, precio, porciones

    def pedir_texto_busqueda(self):
        return input("Ingrese el nombre a buscar: ")

    def pedir_datos_pedido(self):
        codigo = input("Código del plato: ")
        mesa = input("Número de mesa (1-20): ")
        cantidad = input("Cantidad de porciones: ")
        return codigo, mesa, cantidad

    def pedir_numero_pedido(self):
        return input("Número de pedido a anular: ")

    def mostrar_platos(self, platos):
        if not platos:
            print("\nNo hay platos registrados.")
            return
        print(f"\n{'Código':<8} {'Nombre':<22} {'Precio':>8} {'Porciones':>10}")
        print("-" * 51)
        for p in platos:
            print(f"{p.codigo:<8} {p.nombre:<22} ${p.precio:>7.2f} {p.porciones:>10}")

    def mostrar_pedidos(self, pedidos):
        if not pedidos:
            print("\nNo hay pedidos registrados.")
            return
        print(
            f"\n{'N.º':<8} {'Plato':<8} {'Mesa':<6} "
            f"{'Cantidad':<10} {'Total':>8}  {'Fecha':<17} {'Estado':<10}"
        )
        print("-" * 74)
        for p in pedidos:
            print(
                f"{p.numero:<8} {p.codigo_plato:<8} {p.mesa:<6} "
                f"{p.cantidad:<10} ${p.total:>7.2f}  {p.fecha:<17} {p.estado:<10}"
            )

    def mostrar_reporte(self, datos):
        print("\n=== REPORTE GENERAL ===")
        print(f"Total de platos:        {datos['total_platos']}")
        print(f"Porciones disponibles:  {datos['porciones_disponibles']}")
        print(f"Pedidos activos:        {datos['pedidos_activos']}")
        print(f"Pedidos anulados:       {datos['pedidos_anulados']}")
        print(f"Total vendido:          ${datos['total_vendido']:.2f}")
        print("\nPlatos con menos de 5 porciones:")
        if not datos["bajo_stock"]:
            print("  Ninguno.")
        else:
            for p in datos["bajo_stock"]:
                print(f"  - [{p.codigo}] {p.nombre} ({p.porciones} porciones)")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, mensaje):
        print(mensaje)


class VistaCompacta(VistaRestaurante):
    def mostrar_platos(self, platos):
        if not platos:
            print("\nNo hay platos registrados.")
            return
        print("\n--- Menú (Vista Compacta) ---")
        for p in platos:
            estado = "[OK]" if p.porciones >= 5 else "[BAJO]"
            print(
                f"{estado} #{p.codigo} {p.nombre} - ${p.precio:.2f} ({p.porciones} porc.)"
            )