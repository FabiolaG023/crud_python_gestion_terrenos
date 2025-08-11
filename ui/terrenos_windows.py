import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox
from decimal import Decimal
from models.terrenos import terreno, propietario, inquilino, construccion, ventas_terreno  # Asume que tienes estos modelos
from models.proyectos import Proyectos




#Mapeo de los campos
alias_campos = {
    "proyecto_id": "Proyecto",
    "parcela": "Parcela",
    "dc": "DC",
    "manzana": "Manzana",
    "solar": "Solar",
    "contrato": "Contrato",
    "contribuyente": "Contribuyente",
    "area": "Área",
    "plan_titulacion": "Plan Titulación",
    "area_titulada": "Área Titulada",
    "dif_area": "Diferencia Área",
    "matricula": "Matrícula"
}

alias_terreno = {
    "proyecto_id": "Proyecto",
    "parcela": "Parcela",
    "dc": "DC",
    "manzana": "Manzana",
    "solar": "Solar",
    "contrato": "Contrato",
    "contribuyente": "Contribuyente",
    "area": "Área",
    "plan_titulacion": "Plan Titulación",
    "area_titulada": "Área Titulada",
    "dif_area": "Diferencia Área",
    "matricula": "Matrícula"
}

# Mapeo de tipos por tabla y campo
type_map = {
    "terreno": {
        "proyecto_id": int,
        "dc": int,
        "area": Decimal,
        "area_titulada": Decimal,
        "dif_area": Decimal,
    },
    "propietario":{
        "terreno_id": str,
        "doc_iden": str,
        "tipo_doc_iden": str,
        "estado_civil": str,
        "correo": str,
        "telefono": str,
    },
    "inquilino":{
        "terreno_id": str,
        "estatus_ocupacion": str,
        "ocupante": str,
        "nacionalidad": str,
        "cedula_inq": str,
        "telefono_inq": str,
        "indocumentado": bool,
    },
    "construccion":{
        "terreno_id": str,
        "tipo_const": str,
        "tipo_uso": str,
        "material": str,
        "documentacion": bool,
        "tipo_documentacion": str
    },
    "ventas_terreno":{
        "terreno_id": str,
        "telefono": str,
        "fecha": datetime,
        "meses": str,
        "area": Decimal ,
        "cuota": Decimal ,
        "total": Decimal ,
        "pagado": Decimal ,
        "mora": Decimal ,
        "total_pagado": Decimal
    }

    # Añade si quieres conversiones en tablas relacionadas
}

def convertir_valor(tipo_tabla, campo, valor):
    if not valor.strip():
        return None
    tipo = type_map.get(tipo_tabla, {}).get(campo, str)
    try:
        return tipo(valor)
    except Exception:
        return valor


class FormTab:
    def __init__(self, parent, campos, modelo, tipo_tabla, campo_relacion=None, campo_proyecto=None, alias_campos=None):
        self.parent = parent
        self.campos = campos
        self.modelo = modelo
        self.tipo_tabla = tipo_tabla
        self.campo_relacion = campo_relacion  # ej: 'terreno_id' o None
        self.campo_proyecto = campo_proyecto
        self.alias_campos = alias_campos or {}

        self.entries = {}
        self.selected_id = None

        #print(campos)

        form_frame = tk.Frame(parent)
        form_frame.pack(padx=10, pady=10, anchor="w")

        row_actual = 0  # Usamos una variable para controlar las filas

        #crear tabla
        self.tree = ttk.Treeview(parent, columns=campos, show="headings")


        # Si hay campo_relacion, agregamos ComboBox para elegir terreno
        if campo_relacion:
            tk.Label(form_frame, text="Seleccione Terreno").grid(row=row_actual, column=0, sticky="e")
            self.terreno_combo = ttk.Combobox(form_frame, state="readonly", width=27)
            self.terreno_combo.grid(row=row_actual, column=1, padx=5, pady=2)

            # Cargar opciones de terrenos (id y parcela, por ejemplo)
            terrenos_list = [(str(t.id), t.parcela) for t in terreno.select()]
            self.terreno_combo["values"] = [f"{tid} - {parcela}" for tid, parcela in terrenos_list]

            start_row = 2
        else:
            start_row = 0

        if campo_proyecto:
            tk.Label(form_frame, text="Seleccione Proyecto").grid(row=row_actual, column=0, sticky="e")
            self.proyecto_combo = ttk.Combobox(form_frame, state="readonly", width=27)
            self.proyecto_combo.grid(row=row_actual, column=1, padx=5, pady=2)
            # Cargar opciones de terrenos (id y parcela, por ejemplo)
            proyecto_list = [(str(t.id), str(t.nombre) ) for t in Proyectos.select()]
            self.proyecto_combo["values"] = [f"{tid} - {nombre}" for tid, nombre in proyecto_list]

            row_actual += 1
        else:
            start_row = row_actual

        # Agregar entradas para campos (excepto el campo_relacion)
        fila_offset = 1
        for i, campo in enumerate(campos):
            if campo == campo_relacion or campo == campo_proyecto:
                # Este campo no tendrá Entry, está representado en ComboBox
                continue
            label_text = self.alias_campos.get(campo, campo)  # usa alias si existe
            tk.Label(form_frame, text=label_text).grid(row=start_row + fila_offset//2, column=(fila_offset % 2)*2, sticky="e")
            entry = tk.Entry(form_frame, width=30)
            entry.grid(row=start_row + fila_offset//2, column=(fila_offset % 2)*2 + 1, padx=5, pady=2)
            self.entries[campo] = entry
            fila_offset += 1

        # Para los encabezados de columnas en el treeview:
        for campo in campos:
            heading_text = self.alias_campos.get(campo, campo)
            self.tree.heading(campo, text=heading_text)
            self.tree.column(campo, width=100)

        # Botones
        btn_frame = tk.Frame(parent)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Crear", command=self.crear).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Actualizar", command=self.actualizar).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar).grid(row=0, column=2, padx=5)

        # Tabla

        for campo in campos:
            heading_text = self.alias_campos.get(campo, campo)
            self.tree.heading(campo, text=heading_text)
            self.tree.column(campo, width=100)
        self.tree.pack(expand=True, fill="both", pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.cargar_datos()


    def cargar_datos(self):
        self.tree.delete(*self.tree.get_children())
        for item in self.modelo.select():
            valores = []
            for campo in self.campos:
                if campo =="id":
                    continue
                valor = getattr(item, campo)
                valores.append(valor)

            self.tree.insert("", "end", iid=str(item.id), values=valores)

    def on_select(self, event):
        selected = self.tree.selection()


        try:
            if selected:
                self.selected_id = selected[0]  # Esto es el id real
                item = self.modelo.get_by_id(self.selected_id)

                # Actualizar combo si existe campo_relacion
                if self.campo_relacion:
                    terreno_id_value = str(getattr(item, self.campo_relacion))
                    for i, val in enumerate(self.terreno_combo["values"]):
                        if val.startswith(terreno_id_value + " "):
                            self.terreno_combo.current(i)
                            break

                for campo in self.campos:
                    if campo == self.campo_relacion or campo == self.campo_proyecto:
                        continue
                    self.entries[campo].delete(0, tk.END)
                    self.entries[campo].insert(0, str(getattr(item, campo)))

        except self.modelo.DoesNotExist:
            print(f"No existe registro con ID: {self.selected_id}")

    def crear(self):
        datos = {}
        # Asignar terreno_id desde ComboBox si existe
        if self.campo_relacion:
            sel = self.terreno_combo.get()
            if not sel:
                messagebox.showerror("Error", "Debe seleccionar un terreno")
                return
            terreno_id = sel.split(" ")[0]
            datos[self.campo_relacion] = terreno_id

        for campo in self.campos:
            if campo == self.campo_relacion:
                continue
            valor = convertir_valor(self.tipo_tabla, campo, self.entries[campo].get())

            datos[campo] = valor


        try:
            self.modelo.create(**datos)
            self.cargar_datos()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo crear:\n{e}")

    def actualizar(self):
        if self.selected_id:
            item = self.modelo.get_by_id(self.selected_id)
            # Actualizar campo_relacion desde ComboBox terreno
            if self.campo_relacion:
                sel = self.terreno_combo.get()
                if not sel:
                    messagebox.showerror("Error", "Debe seleccionar un terreno")
                    return
                terreno_id = sel.split(" ")[0]
                setattr(item, self.campo_relacion, int(terreno_id))
            # Actualizar campo_proyecto desde ComboBox proyecto
            if self.campo_proyecto:
                sel = self.proyecto_combo.get()
                if not sel:
                    messagebox.showerror("Error", "Debe seleccionar un proyecto")
                    return
                proyecto_id = sel.split(" ")[0]
                setattr(item, self.campo_proyecto, int(proyecto_id))

            # Actualizar los demás campos desde entries
            for campo in self.campos:
                if campo == self.campo_relacion or campo == self.campo_proyecto:
                    continue
                valor = convertir_valor(self.tipo_tabla, campo, self.entries[campo].get())
                setattr(item, campo, valor)

            item.save()
            self.cargar_datos()

    def eliminar(self):
        if self.selected_id:
            item = self.modelo.get_by_id(self.selected_id)
            item.delete_instance()
            self.selected_id = None

            # Limpiar formulario
            if self.campo_relacion:
                self.terreno_combo.set('')
            for entry in self.entries.values():
                entry.delete(0, tk.END)

            self.cargar_datos()


    def cargar_datos_filtrados(self, proyecto_id):
        self.tree.delete(*self.tree.get_children())
        for item in self.modelo.select().where(getattr(self.modelo, "proyecto_id") == proyecto_id):
            valores = [getattr(item, campo) for campo in self.campos]
            self.tree.insert("", "end", iid=str(item.id), values=valores)




class TerrenoApp:
    def __init__(self, proyecto_seleccionado=None):
        self.root = tk.Tk()
        self.root.title("Gestión de Terrenos ")
        self.root.geometry("1200x800")



        notebook = ttk.Notebook(self.root)
        notebook.pack(expand=True, fill="both")

        self.proyecto_actual = proyecto_seleccionado

        campos_terreno = [
            "proyecto_id","parcela", "dc", "manzana", "solar", "contrato", "contribuyente",
            "area", "plan_titulacion", "area_titulada", "dif_area", "matricula"
        ]
        campos_propietario = [
            "terreno_id", "doc_iden", "tipo_doc_iden", "estado_civil", "correo", "telefono"
        ]
        campos_inquilino = [
            "terreno_id", "estatus_ocupacion", "ocupante", "nacionalidad", "cedula_inq",
            "telefono_inq", "indocumentado"
        ]
        campos_construccion = [
            "terreno_id", "tipo_const", "tipo_uso", "material", "documentacion", "tipo_documentacion"
        ]
        campos_ventas_terreno = [
            "terreno_id","telefono","fecha","meses","area","cuota","total","pagado","mora", "total_pagado"
        ]

        tab1 = tk.Frame(notebook)
        tab2 = tk.Frame(notebook)
        tab3 = tk.Frame(notebook)
        tab4 = tk.Frame(notebook)
        tab5 = tk.Frame(notebook)

        notebook.add(tab1, text="Terreno")
        notebook.add(tab2, text="Propietario")
        notebook.add(tab3, text="Inquilino")
        notebook.add(tab4, text="Construcción")
        notebook.add(tab5, text="Ventas_terreno")

        self.form_terreno = FormTab(tab1, campos_terreno, terreno, "terreno",campo_proyecto="proyecto_id", alias_campos=alias_terreno )
        self.form_propietario = FormTab(tab2, campos_propietario, propietario, "propietario", campo_relacion="terreno_id")
        self.form_inquilino = FormTab(tab3, campos_inquilino, inquilino, "inquilino", campo_relacion="terreno_id")
        self.form_construccion = FormTab(tab4, campos_construccion, construccion, "construccion", campo_relacion="terreno_id")
        self.form_ventas_terreno = FormTab(tab5, campos_ventas_terreno, ventas_terreno, "ventas_terreno",campo_relacion="terreno_id")

        if self.proyecto_actual:
            # Forzar proyecto_id en el formulario para no poder cambiarlo:
            self.form_terreno.proyecto_combo.set(f"{proyecto_seleccionado[0]} -  {proyecto_seleccionado[2]}")
            self.form_terreno.proyecto_combo.config(state="disabled")

        self.root.mainloop()

    def actualizar_proyecto(self, proyecto):
        self.proyecto_actual = proyecto
        self.form_terreno.proyecto_combo.set(f"{proyecto.id} - {proyecto.nombre}")
        self.form_terreno.proyecto_combo.config(state="disabled")
        # Recarga los datos de terrenos con filtro de proyecto
        self.form_terreno.cargar_datos_filtrados(proyecto.id)

if __name__ == "__main__":
    TerrenoApp()
