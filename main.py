import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import TareaApp

if __name__ == "__main__":
    root = tk.Tk()
    # Instancia de la capa de servicio
    servicio = TareaServicio()
    # Instancia de la UI con inyección de dependencias
    app = TareaApp(root, servicio)
    root.mainloop()  #fin