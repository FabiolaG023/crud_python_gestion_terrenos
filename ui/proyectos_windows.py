import tkinter as tk
from tkinter import ttk
from services.proyectos_services import ProyectosService

class ProyectoSelector(tk.Toplevel):
    def __init__(self, parent, callback):
        super().__init__(parent)
        self.title("Seleccionar Proyecto")
        self.geometry("400x300")
        self.callback = callback  # Guardar el callback

        tk.Label(self, text="Seleccione un proyecto:").pack(pady=10)

        self.tree = ttk.Treeview(self, columns=("ID", "Codigo","Nombre"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Codigo", text="Codigo del Proyecto")
        self.tree.heading("Nombre", text="Nombre del Proyecto")
        self.tree.pack(fill="both", expand=True)

        proyectos = ProyectosService.list()
        for proyecto in proyectos:
            self.tree.insert("", "end", values=(proyecto.id, proyecto.codigo, proyecto.nombre))

        tk.Button(self, text="Seleccionar", command=self.seleccionar).pack(pady=10)

    def seleccionar(self):
        seleccionado = self.tree.selection()
        if seleccionado:
            valores = self.tree.item(seleccionado)["values"]
            self.callback(valores)  # Llamar al callback con el proyecto
            self.destroy()
