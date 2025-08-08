import tkinter as tk
from services.auth_service import AuthService
#from ui.item_window import open_item_window
from ui.terrenos_windows import TerrenoApp

#AGREGAR LOS DAMAS CAMPOS PARA GUARDAR
# REDIMENCIONAR
# DAR ESTILOS


def login():
    username = entry_user.get()
    password = entry_pass.get()
    user = AuthService.login(username, password)
    if user:
        root.destroy()
        TerrenoApp()
    else:
        label_status.config(text="❌ Usuario o contraseña inválido")

def register():
    username = entry_user.get()
    password = entry_pass.get()
    AuthService.register(username, password)
    label_status.config(text="✅ Usuario registrado")

from models.db import init_db
init_db()

# Ejecutar





root = tk.Tk()
root.title("Login")
root.geometry("350x200")
#root.geometry("1100x700")
root.resizable(False, True)




tk.Label(root, text='INICIAR DE SECCION').pack(pady=10)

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
