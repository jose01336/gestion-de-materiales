import tkinter as tk
from tkinter import ttk, messagebox
import database  

ventana = tk.Tk()
ventana.title("Sistema de Registro de Materiales")
ventana.geometry("700x400")

label_nombre = tk.Label(ventana, text="Nombre del material")
label_nombre.grid(row=0, column=0, padx=10, pady=5)
entry_nombre = tk.Entry(ventana)
entry_nombre.grid(row=0, column=1, padx=10, pady=5)

label_cantidad = tk.Label(ventana, text="Cantidad")
label_cantidad.grid(row=1, column=0, padx=10, pady=5)
entry_cantidad = tk.Entry(ventana)
entry_cantidad.grid(row=1, column=1, padx=10, pady=5)

label_estado = tk.Label(ventana, text="Estado")
label_estado.grid(row=2, column=0, padx=10, pady=5)
entry_estado = tk.Entry(ventana)
entry_estado.grid(row=2, column=1, padx=10, pady=5)

label_ubicacion = tk.Label(ventana, text="Ubicación")
label_ubicacion.grid(row=3, column=0, padx=10, pady=5)
entry_ubicacion = tk.Entry(ventana)
entry_ubicacion.grid(row=3, column=1, padx=10, pady=5)

label_fecha = tk.Label(ventana, text="Fecha de ingreso")
label_fecha.grid(row=4, column=0, padx=10, pady=5)
entry_fecha = tk.Entry(ventana)
entry_fecha.grid(row=4, column=1, padx=10, pady=5)

btn_agregar = tk.Button(ventana, text="Agregar")
btn_agregar.grid(row=5, column=0, padx=10, pady=10)

btn_consultar = tk.Button(ventana, text="Consultar")
btn_consultar.grid(row=5, column=1, padx=10, pady=10)

btn_actualizar = tk.Button(ventana, text="Actualizar")
btn_actualizar.grid(row=6, column=0, padx=10, pady=10)

btn_eliminar = tk.Button(ventana, text="Eliminar")
btn_eliminar.grid(row=6, column=1, padx=10, pady=10)


tabla = ttk.Treeview(ventana, columns=("ID", "Nombre", "Cantidad", "Estado", "Ubicación", "Fecha"), show="headings")
tabla.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

tabla.heading("ID", text="ID")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Cantidad", text="Cantidad")
tabla.heading("Estado", text="Estado")
tabla.heading("Ubicación", text="Ubicación")
tabla.heading("Fecha", text="Fecha")




def agregar_material():
    nombre = entry_nombre.get().strip()
    cantidad = entry_cantidad.get().strip()
    estado = entry_estado.get().strip()
    ubicacion = entry_ubicacion.get().strip()
    fecha = entry_fecha.get().strip()

    if nombre and cantidad and estado and ubicacion and fecha:
        try:
            cantidad = int(cantidad)  # convertir cantidad a número
            database.insertar_material(nombre, cantidad, estado, ubicacion, fecha)
            messagebox.showinfo("Éxito", "Material agregado correctamente")
            mostrar_materiales()  # refrescar la tabla
        except ValueError:
            messagebox.showwarning("Error", "La cantidad debe ser un número")
    else:
        messagebox.showwarning("Error", "Todos los campos son obligatorios")

def mostrar_materiales():
    for fila in tabla.get_children():
        tabla.delete(fila)

    materiales = database.consultar_materiales()
    for m in materiales:
        tabla.insert("", "end", values=m)

def actualizar_material():
    seleccionado = tabla.selection()
    if seleccionado:
        valores = tabla.item(seleccionado)["values"]
        id = valores[0]

        nombre = entry_nombre.get()
        cantidad = entry_cantidad.get()
        estado = entry_estado.get()
        ubicacion = entry_ubicacion.get()
        fecha = entry_fecha.get()

        database.actualizar_material(id, nombre, cantidad, estado, ubicacion, fecha)
        messagebox.showinfo("Éxito", "Material se a actualizado correctamente")
        mostrar_materiales()
    else:
        messagebox.showwarning("Érror", "Debes selexionar un valos de los que estan enla tabla")

def eliminar_material():
    seleccionado = tabla.selection()
    if seleccionado:
        valores = tabla.item(seleccionado)["values"]
        id = valores[0]

        database.eliminar_material(id)
        messagebox.showinfo("Éxito", "El material se a eliminado de forma correcta")
        mostrar_materiales()
    else:
        messagebox.showwarning("Error", "se deve seleccionar un material de los que se encuentran enla tabla")

def seleccionar_material(event):
    seleccionado = tabla.selection()
    if seleccionado:
        valores = tabla.item(seleccionado)["values"]
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, valores[1])
        entry_cantidad.delete(0, tk.END)
        entry_cantidad.insert(0, valores[2])
        entry_estado.delete(0, tk.END)
        entry_estado.insert(0, valores[3])
        entry_ubicacion.delete(0, tk.END)
        entry_ubicacion.insert(0, valores[4])
        entry_fecha.delete(0, tk.END)
        entry_fecha.insert(0, valores[5])

btn_agregar.config(command=agregar_material)
btn_consultar.config(command=mostrar_materiales)
btn_actualizar.config(command=actualizar_material)
btn_eliminar.config(command=eliminar_material)  

tabla.bind("<<TreeviewSelect>>", seleccionar_material)

ventana.mainloop()