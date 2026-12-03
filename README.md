# POO II · Guía Práctica 2 · Patrón MVC con Qt Designer

**Pareja N.º 14** · **Caso 14: Restaurante «Menú del día»**

TEC Azuay · POO II · Período 2026-2P

## Integrantes

| Nombre | Usuario de GitHub |
|---|---|
| Santiago Brito | [@Santiago444444](https://github.com/Santiago444444) |
| Gerard Perez | [@AzhelGPR10101](https://github.com/AzhelGPR10101) |

## Contenido del repositorio

```text
.
├── README.md
└── caso_14/
    ├── main.py
    ├── estilo.qss
    ├── Modelo/
    │   ├── Plato.py
    │   ├── Pedido.py
    │   └── Restaurante.py
    ├── Vista/
    │   ├── VistaRestaurante.py
    │   └── ventana_restaurante.ui
    ├── Controlador/
    │   └── ControladorRestaurante.py
    └── Capturas/
        ├── caso14_1_inicio.png
        ├── caso14_2_plato.png
        ├── caso14_3_pedido.png
        ├── caso14_4_mesa.png
        ├── caso14_5_codigo.png
        ├── caso14_6_anular.png
        ├── caso14_7_anulado.png
        └── caso14_8_persistencia.png
```

## Cómo ejecutar

Requisitos: **Python 3.12 o 3.13** y **PyQt6**.

Instalar dependencia:

```bash
pip install PyQt6
```

Ejecutar el Caso 14:

```bash
cd caso_14
python main.py
```

Ejecute siempre desde la carpeta del proyecto. El caso 14 crea `platos.txt` y `pedidos.txt` en su carpeta al pulsar **Guardar y salir**, y los vuelve a leer al abrir el programa. `registro_mvc` guarda en `registros.csv`.

## Caso 14: Restaurante «Menú del día»

Sistema para registrar platos y los pedidos de las mesas, separado en **Modelo, Vista y Controlador**.

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Modelo | `Plato.py`, `Pedido.py`, `Restaurante.py` | Datos, reglas (`ValueError`), búsqueda, reporte y archivos `.txt` |
| Vista | `VistaRestaurante.py` y `ventana_restaurante.ui` | Ventana de Qt Designer: lee lo escrito y muestra resultados |
| Controlador | `ControladorRestaurante.py` | Conecta los botones con el modelo y le dice a la vista qué mostrar |

Reglas que valida el modelo: nombre obligatorio y sin comas, precio y cantidad mayores que 0, código existente, porciones suficientes, mesa entre 1 y 20, y anular solo pedidos activos (las porciones vuelven al plato).

### Opciones de la guía en la ventana

| Opción | Dónde está |
|---|---|
| 1. Registrar plato | Tarjeta «Registrar plato» |
| 2. Mostrar platos | Tabla «Platos» |
| 3. Registrar pedido | Tarjeta «Registrar pedido» |
| 4. Buscar por nombre | Buscador del encabezado de la tabla «Platos» (botón «Todos» para limpiar) |
| 5. Anular pedido | Tarjeta «Anular pedido» |
| 6. Mostrar pedidos | Tabla «Pedidos» |
| 7. Reporte general | Panel «Reporte» |
| 8. Salir (guarda los archivos) | Botón «Guardar y salir» |

### Pruebas del caso 14

| Prueba | Resultado esperado | Captura |
|---|---|---|
| Al abrir | Se ven los 3 platos iniciales (Almuerzo ejecutivo, Mote pillo, Cuy asado) | ![Inicio](caso_14/Capturas/caso14_1_inicio.png) |
| Registrar un plato nuevo | Recibe el código 4; con el nombre vacío sale un error | ![Registro de plato](caso_14/Capturas/caso14_2_plato.png) |
| Pedido: código 1, cantidad 2, mesa 5 | Pedido N.º 1 registrado. Total: $7.00. Quedan 38 porciones | ![Registro de pedido](caso_14/Capturas/caso14_3_pedido.png) |
| Pedido: código 2, mesa 25 | Error: la mesa debe estar entre 1 y 20 | ![Validación de mesa](caso_14/Capturas/caso14_4_mesa.png) |
| Pedido con el código 9 | Error: no existe ese código | ![Validación de código](caso_14/Capturas/caso14_5_codigo.png) |
| Anular el pedido 1 | Se devuelven 2 porciones al código 1 | ![Anulación de pedido](caso_14/Capturas/caso14_6_anular.png) |
| Anular el pedido 1 otra vez | Error: el pedido ya está anulado | ![Pedido ya anulado](caso_14/Capturas/caso14_7_anulado.png) |
| Guardar y salir, y volver a ejecutar | Los datos se conservan | ![Persistencia de datos](caso_14/Capturas/caso14_8_persistencia.png) |

## Qué hizo cada integrante

### Santiago Brito

- Desarrollo de la estructura base de las vistas.
- Implementación de métodos de lectura y limpieza de datos.
- Implementación del manejo de mensajes y validaciones.
- Desarrollo y actualización de las vistas y reportes.
- Modificaciones y correcciones en el archivo principal (`main.py`).
- Integración de imágenes en el proyecto.
- Corrección de errores relacionados con la interfaz y el funcionamiento del proyecto MVC.

### Gerard Perez

- Organización y adaptación de los modelos para cumplir con la separación de responsabilidades del patrón MVC.
- Desarrollo del `ControladorRestaurante` y del archivo principal.
- Implementación y corrección del método `ejecutar` del controlador.
- Adaptación del proyecto a PyQt6.
- Diseño e integración de la interfaz gráfica mediante Qt Designer.
- Obtención e integración del logotipo del proyecto.
- Corrección de errores en los archivos `.ui` y configuración de la ventana.
- Organización de imports y documentación mediante docstrings.

El detalle completo de los cambios realizados por cada integrante se encuentra en el historial de commits del repositorio.
