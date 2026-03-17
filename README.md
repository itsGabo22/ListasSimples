# Taller Listas Simples (Lista Enlazada Simple) - Tareas Pendientes

## Descripción
Este proyecto resuelve un taller de **Estructuras de Datos** implementando una **Lista Enlazada Simple** en Python para gestionar una lista de **tareas pendientes**.

- Cada tarea se guarda en un **nodo** (`Nodo`) que contiene la información de la tarea y una referencia (`next`) al siguiente nodo.
- La lista se administra con la clase **`ListaSimple`**, que mantiene un puntero a la **cabeza** (`head`) y permite insertar y recorrer la lista.
- **No se permite eliminar tareas** (no hay función/botón de eliminación).
- Incluye una **interfaz gráfica (Frontend)** hecha con **Tkinter** para agregar tareas, ver la lista y **marcar una tarea como completada**.

## Requisitos
- Python 3.x
- `customtkinter` para la interfaz gráfica oscura

## Cómo ejecutar
1. Abre una terminal en la carpeta del proyecto.
2. (Solo la primera vez) instala la dependencia:

```bash
pip install customtkinter
```

3. Luego ejecuta:

```bash
python main.py
```

## Uso (GUI)
- Escribe una descripción en **"Nueva tarea"**.
- Presiona **Agregar** o la tecla **Enter**.
- La lista se mostrará abajo y el total de tareas se actualizará.
- Para marcar una tarea como completada, escribe su número (por ejemplo, `1`, `2`, etc.) en el campo **"Marcar completada #"` y pulsa el botón **Marcar**. En el listado, las tareas completas se ven con `[✓]`.

## Nota sobre la restricción del taller
La estructura que almacena las tareas es una **lista enlazada construida con nodos**. No se usan listas/arreglos/diccionarios de Python para guardar las tareas en memoria.

