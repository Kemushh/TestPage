import tkinter as tk

def abrir_secundaria():
    nueva_ventana = tk.Toplevel(root)
    nueva_ventana.title("Ventana Secundaria")
    nueva_ventana.geometry("200x150")

root = tk.Tk()
root.title("Principal")
tk.Button(root, text="Abrir Ventana", command=abrir_secundaria).pack()
root.mainloop()   