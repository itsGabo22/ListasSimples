import customtkinter as ctk


class Node:
    def __init__(self, number: int, description: str):
        self.number = number
        self.description = description
        self.completed = False  # Tarea marcada como hecha o no
        # Puntero al siguiente nodo de la lista
        self.next = None


class LinkedList:
    def __init__(self):
        # Inicio y final de la lista enlazada
        self.head = None
        self.tail = None
        self._counter = 0

    def is_empty(self) -> bool:
        return self.head is None

    def add_task(self, description: str) -> Node:
        description = (description or "").strip()
        if not description:
            raise ValueError("La descripción de la tarea no puede estar vacía.")

        self._counter += 1
        new_node = Node(self._counter, description)

        if self.is_empty():
            # Cuando la lista está vacía, head y tail apuntan al mismo nodo
            self.head = new_node
            self.tail = new_node
            return new_node

        # Si ya hay nodos, engancho el nuevo al final
        self.tail.next = new_node
        self.tail = new_node
        return new_node

    def traverse(self):
        current = self.head
        while current is not None:
            yield current
            current = current.next  # Me muevo al siguiente nodo

    def count(self) -> int:
        # Devuelvo el total de tareas creadas
        return self._counter

    def mark_completed(self, task_number: int) -> bool:
        """Marca como completada la tarea con ese número.

        Retorna True si la encontró y la marcó, False en caso contrario.
        """
        current = self.head
        while current is not None:
            if current.number == task_number:
                current.completed = True
                return True
            # Mientras no sea, sigo avanzando en la lista
            current = current.next
        return False


class App:
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("Taller Listas Simples - Tareas Pendientes")
        self.root.geometry("900x520")
        self.root.minsize(820, 460)

        self.linked_list = LinkedList()
        # Última tarea buscada (por número) para resaltarla
        self._last_found_number = 0
        self._build_ui()
        self._load_demo_contacts()
        self._refrescar_vista()

    def _build_ui(self):
        # Tema oscuro profesional (gris muy oscuro + acentos verdes)
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("green")

        main_frame = ctk.CTkFrame(self.root, fg_color="#020617")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        top_frame = ctk.CTkFrame(main_frame, fg_color="#020617")
        top_frame.pack(fill="x", pady=(0, 10), padx=10)

        title_label = ctk.CTkLabel(
            top_frame,
            text="LISTA DE TAREAS PENDIENTES",
            font=("Segoe UI", 20, "bold"),
            text_color="#6EE7B7",
        )
        title_label.pack(anchor="w", pady=(6, 0), padx=10)

        subtitle_label = ctk.CTkLabel(
            top_frame,
            text="Cada tarea es un nodo con un puntero al siguiente (next)",
            font=("Segoe UI", 12),
            text_color="#D1FAE5",
        )
        subtitle_label.pack(anchor="w", pady=(0, 10), padx=10)

        # Contenedor principal: sidebar (izquierda) + visualizador (derecha)
        content_frame = ctk.CTkFrame(main_frame, fg_color="#020617")
        content_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        content_frame.grid_columnconfigure(0, weight=0)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_rowconfigure(0, weight=1)

        # Panel lateral (sidebar) para formularios y acciones de tareas
        sidebar = ctk.CTkFrame(content_frame, fg_color="#020617")
        sidebar.grid(row=0, column=0, sticky="nsw", padx=(0, 12))

        form_frame = ctk.CTkFrame(sidebar, fg_color="#111827", corner_radius=10)
        form_frame.pack(fill="x", pady=(4, 8))

        ctk.CTkLabel(
            form_frame, text="Nueva tarea", text_color="#E5E7EB", font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=12, pady=(10, 6))

        # Único campo: descripción de la tarea
        ctk.CTkLabel(form_frame, text="Descripción", text_color="#D1D5DB").pack(
            anchor="w", padx=12
        )
        self.entry_description = ctk.CTkEntry(
            form_frame, placeholder_text="Ej: Estudiar listas enlazadas"
        )
        self.entry_description.pack(fill="x", padx=12, pady=(2, 8))

        # Campo para operaciones con número de tarea
        ctk.CTkLabel(form_frame, text="Número de tarea", text_color="#D1D5DB").pack(
            anchor="w", padx=12
        )
        self.entry_number = ctk.CTkEntry(form_frame, placeholder_text="Ej: 1, 2, 3...")
        self.entry_number.pack(fill="x", padx=12, pady=(2, 12))

        # Botones principales
        buttons_frame = ctk.CTkFrame(sidebar, fg_color="#020617")
        buttons_frame.pack(fill="x", pady=(4, 8))

        self.add_button = ctk.CTkButton(
            buttons_frame,
            text="Agregar tarea",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="white",
            command=self._on_add,
        )
        self.add_button.pack(fill="x", padx=2, pady=(0, 6))

        self.search_button = ctk.CTkButton(
            buttons_frame,
            text="Buscar por número",
            fg_color="#10B981",
            hover_color="#059669",
            text_color="black",
            command=self._on_search,
        )
        self.search_button.pack(fill="x", padx=2, pady=(0, 6))

        self.complete_button = ctk.CTkButton(
            buttons_frame,
            text="Marcar como completada",
            fg_color="#F59E0B",
            hover_color="#D97706",
            text_color="black",
            command=self._on_mark_completed,
        )
        self.complete_button.pack(fill="x", padx=2, pady=(0, 6))

        # Zona de notificaciones tipo "toast" sencilla
        self.toast_label = ctk.CTkLabel(
            sidebar,
            text="",
            text_color="#F9FAFB",
            fg_color="#111827",
            corner_radius=8,
            anchor="w",
        )
        self.toast_label.pack(fill="x", padx=2, pady=(8, 0))

        # Panel central: visualizador de tareas (tarjetas + flechas)
        viewer_frame = ctk.CTkFrame(content_frame, fg_color="#020617")
        viewer_frame.grid(row=0, column=1, sticky="nsew")

        ctk.CTkLabel(
            viewer_frame,
            text="Tareas (nodos de la lista)",
            text_color="#E5E7EB",
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="w", padx=4, pady=(4, 4))

        self.cards_area = ctk.CTkScrollableFrame(
            viewer_frame,
            fg_color="#020617",
            corner_radius=8,
        )
        self.cards_area.pack(fill="both", expand=True, padx=4, pady=(0, 8))

        bottom_bar = ctk.CTkFrame(viewer_frame, fg_color="#020617")
        bottom_bar.pack(fill="x", padx=4, pady=(0, 4))
        self.total_label = ctk.CTkLabel(
            bottom_bar, text="Total: 0", text_color="#ECFDF5"
        )
        self.total_label.pack(side="left")

        self.completed_label = ctk.CTkLabel(
            bottom_bar, text="Completadas: 0 (0%)", text_color="#A7F3D0"
        )
        self.completed_label.pack(side="left", padx=(12, 0))

    def _load_demo_contacts(self):
        # Pequeña demo en consola para mostrar que la lista funciona
        print("=== DEMO (consola) - Insertando tareas de prueba ===")
        task1 = self.linked_list.add_task("Estudiar listas enlazadas simples")
        print(f"Insertada tarea #{task1.number}: {task1.description}")

        task2 = self.linked_list.add_task("Hacer el taller en Python")
        print(f"Insertada tarea #{task2.number}: {task2.description}")

        task3 = self.linked_list.add_task("Probar la interfaz gráfica")
        print(f"Insertada tarea #{task3.number}: {task3.description}")
        print("=== FIN DEMO ===\n")

    def _on_add(self):
        try:
            node = self.linked_list.add_task(self.entry_description.get())
        except ValueError as e:
            self._show_toast(f"Error: {e}", error=True)
            return

        # Limpio el campo y vuelvo a pintar la lista
        self.entry_description.delete(0, "end")
        self._last_found_number = 0

        self._show_toast(f"Tarea agregada: #{node.number}", error=False)
        self._refrescar_vista()

    def _on_search(self):
        text_number = (self.entry_number.get() or "").strip()
        if not text_number.isdigit():
            self._show_toast("Escribe un número de tarea válido.", error=True)
            return

        number = int(text_number)
        # Busco recorriendo la lista a mano
        current = self.linked_list.head
        found = None
        while current is not None:
            if current.number == number:
                found = current
                break
            current = current.next

        if found is None:
            self._last_found_number = 0
            self._show_toast("Tarea no encontrada.", error=True)
        else:
            self._last_found_number = found.number
            self._show_toast(f"Tarea encontrada: #{found.number}", error=False)
        self._refrescar_vista()

    def _show_toast(self, message: str, error: bool = False):
        # Zona de feedback sencillo tipo "toast"
        self.toast_label.configure(text=message)
        if error:
            self.toast_label.configure(text_color="#FCA5A5")
        else:
            self.toast_label.configure(text_color="#BBF7D0")

        # Borro el mensaje después de unos segundos
        self.root.after(3500, lambda: self.toast_label.configure(text=""))

    def _on_mark_completed(self):
        text_number = (self.entry_number.get() or "").strip()
        if not text_number.isdigit():
            self._show_toast("Escribe un número de tarea válido para marcar.", error=True)
            return

        number = int(text_number)
        marked = self.linked_list.mark_completed(number)
        if not marked:
            self._show_toast("No encontré una tarea con ese número.", error=True)
            return

        self._show_toast(f"Tarea #{number} marcada como completada.", error=False)
        self._refrescar_vista()

    def _refrescar_vista(self):
        # Limpio el área de tarjetas antes de volver a dibujar
        for child in self.cards_area.winfo_children():
            child.destroy()

        if self.linked_list.is_empty():
            ctk.CTkLabel(
                self.cards_area,
                text="Lista vacía",
                text_color="#9CA3AF",
            ).pack(pady=8)
        else:
            current = self.linked_list.head
            # Recorro nodo por nodo y creo una tarjeta para cada tarea
            completed_count = 0
            while current is not None:
                card_bg = "#111827"
                border_color = "#1F2937"
                if current.number == self._last_found_number:
                    # Si es la última buscada, la resalto un poco
                    card_bg = "#022c22"
                    border_color = "#10B981"

                card = ctk.CTkFrame(
                    self.cards_area,
                    fg_color=card_bg,
                    corner_radius=12,
                    border_width=2,
                    border_color=border_color,
                )
                card.pack(fill="x", padx=6, pady=(6, 2))

                marker = "✓" if current.completed else "·"
                title = ctk.CTkLabel(
                    card,
                    text=f"[{marker}] Tarea #{current.number}",
                    text_color="#E5E7EB",
                    font=("Segoe UI", 13, "bold"),
                )
                title.pack(anchor="w", padx=10, pady=(6, 0))

                desc_label = ctk.CTkLabel(
                    card,
                    text=current.description,
                    text_color="#D1D5DB",
                )
                desc_label.pack(anchor="w", padx=10, pady=(0, 4))

                # Flecha que representa el puntero next
                arrow_text = "➜"
                arrow_label = ctk.CTkLabel(
                    self.cards_area,
                    text=arrow_text,
                    text_color="#4B5563",
                    font=("Segoe UI", 16, "bold"),
                )
                arrow_label.pack(pady=(0, 0))

                if current.completed:
                    completed_count += 1

                current = current.next  # Paso al siguiente nodo

            # Al final de la cadena, muestro NULL/None
            null_label = ctk.CTkLabel(
                self.cards_area,
                text="NULL",
                text_color="#6B7280",
                font=("Segoe UI", 13, "bold"),
            )
            null_label.pack(pady=(4, 8))

        total = self.linked_list.count()
        self.total_label.configure(text=f"Total: {total}")

        if total == 0:
            percent_text = "Completadas: 0 (0%)"
        else:
            percent = int((completed_count * 100) / total)
            percent_text = f"Completadas: {completed_count} ({percent}%)"

        self.completed_label.configure(text=percent_text)


def main():
    root = ctk.CTk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()

