# Arbórea — Gestor de Tareas BST

Aplicación de escritorio para gestión de tareas y proyectos, construida sobre un **Árbol Binario de Búsqueda (BST)** como estructura de datos principal.

Desarrollada en Python con interfaz gráfica CustomTkinter.

## Integrantes

- Juan Fernando Pertuz
- Camilo López
- Daniela Acosta

## Funcionalidades

- Crear, editar y eliminar tareas y proyectos
- Atributos por nodo: nombre, tipo, prioridad, fecha de vencimiento, etiquetas y notas
- Visualización interactiva del árbol en pantalla
- Búsqueda por código con animación del recorrido BST
- Búsqueda por texto (nombre, notas, etiquetas)
- Recorridos in-orden, pre-orden y post-orden
- Panel de detalles con métricas del nodo (profundidad, altura, subárbol)

## Requisitos

- Python 3.10+
- customtkinter

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

## Estructura del proyecto

```
task_management/
├── main.py              # Punto de entrada
├── constants.py         # Colores, fuentes y constantes de UI
├── utils.py             # Helpers
├── requirements.txt
├── NOMBRES.md
├── models/
│   ├── nodo.py          # Clase Nodo
│   └── arbol.py         # Clase Arbol (BST)
└── ui/
    ├── app.py           # Controlador principal
    ├── topbar.py        # Barra superior y búsqueda
    ├── canvas_tree.py   # Visualización del árbol
    ├── side_panel.py    # Panel de detalles y edición
    ├── traversal_bar.py # Barra de recorridos
    └── dialogs/
        ├── crear.py     # Diálogo nueva tarea
        └── eliminar.py  # Diálogo confirmación eliminar
```
