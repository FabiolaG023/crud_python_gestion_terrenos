import tkinter as tk
from services.auth_service import AuthService
from ui.proyectos_windows import ProyectoSelector
from ui.terrenos_windows import TerrenoApp
from models.db import init_db

proyecto_id_global = []

def login():
    username = entry_user.get()
    password = entry_pass.get()
    user = AuthService.login(username, password)
    if user:
        label_status.config(text="✅ Usuario autenticado")
        abrir_selector_proyecto()
    else:
        label_status.config(text="❌ Usuario o contraseña inválido")

def register():
    username = entry_user.get()
    password = entry_pass.get()
    AuthService.register(username, password)
    label_status.config(text="✅ Usuario registrado")

def abrir_selector_proyecto():
    # Crear ventana de selección
    selector = ProyectoSelector(root, on_proyecto_seleccionado)
    selector.grab_set()
    selector.focus_set()

def on_proyecto_seleccionado(proyecto):
    global proyecto_id_global
    proyecto_id_global = proyecto  # Guarda el ID del proyecto
    print("Proyecto seleccionado:", proyecto)
    TerrenoApp(proyecto_id_global)

# Inicializar DB
init_db()

# Ejecutar
root = tk.Tk()
root.title("Login")
root.geometry("300x350")
root.resizable(False, False)

tk.Label(root, text='INICIAR SESIÓN').pack(pady=10)

tk.Label(root, text="Usuario:").pack()
entry_user = tk.Entry(root)
entry_user.pack()

tk.Label(root, text="Contraseña:").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

tk.Button(root, text="Iniciar sesión", command=login).pack(pady=8)
tk.Button(root, text="Registrarse", command=register).pack()

label_status = tk.Label(root, text="")
label_status.pack()

root.mainloop()
