import tkinter as tk
from tkinter import ttk
from servicios.tarea_servicio import TareaServicio


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        # Servicio (lógica)
        self.servicio = TareaServicio()

        # ------------------------
        # INPUT
        # ------------------------
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento ENTER (teclado)
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # ------------------------
        # BOTONES
        # ------------------------
        frame_botones = tk.Frame(root)
        frame_botones.pack()

        tk.Button(frame_botones, text="Añadir Tarea", command=self.agregar_tarea).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Marcar Completada", command=self.completar_tarea).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Eliminar", command=self.eliminar_tarea).grid(row=0, column=2, padx=5)

        # ------------------------
        # LISTA (TREEVIEW)
        # ------------------------
        self.tree = ttk.Treeview(root, columns=("ID", "Descripción"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Descripción", text="Descripción")
        self.tree.pack(pady=10)

        # Evento doble clic (ratón)
        self.tree.bind("<Double-1>", self.doble_click_completar)

        # ------------------------
        # ATAJOS DE TECLADO
        # ------------------------
        self.root.bind("c", self.completar_tarea_evento)
        self.root.bind("C", self.completar_tarea_evento)

        self.root.bind("<Delete>", self.eliminar_tarea_evento)
        self.root.bind("d", self.eliminar_tarea_evento)
        self.root.bind("D", self.eliminar_tarea_evento)

        self.root.bind("<Escape>", self.cerrar_app)

    # ------------------------
    # FUNCIONES
    # ------------------------

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def agregar_tarea(self):
        texto = self.entry.get()

        if texto != "":
            tarea = self.servicio.agregar_tarea(texto)

            self.tree.insert("", "end", iid=tarea.id,
                             values=(tarea.id, tarea.descripcion))

            self.entry.delete(0, tk.END)

    def completar_tarea(self):
        seleccion = self.tree.selection()

        if seleccion:
            id_tarea = int(seleccion[0])

            self.servicio.completar_tarea(id_tarea)

            # Feedback visual (gris)
            self.tree.item(seleccion, tags=("completada",))
            self.tree.tag_configure("completada", foreground="gray")

    def eliminar_tarea(self):
        seleccion = self.tree.selection()

        if seleccion:
            id_tarea = int(seleccion[0])

            self.servicio.eliminar_tarea(id_tarea)

            self.tree.delete(seleccion)

    def doble_click_completar(self, event):
        self.completar_tarea()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    def eliminar_tarea_evento(self, event):
        self.eliminar_tarea()

    def cerrar_app(self, event):
        self.root.quit()