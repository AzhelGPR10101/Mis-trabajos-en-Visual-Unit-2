from Vista.VistaRestaurante import VistaRestaurante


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