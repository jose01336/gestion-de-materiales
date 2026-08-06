import sqlite3

def crear_tabla():
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS materiales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            estado TEXT NOT NULL,
            ubicacion TEXT NOT NULL,
            fecha_ingreso TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

def insertar_material(nombre, cantidad, estado, ubicacion, fecha_ingreso):
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO materiales (nombre, cantidad, estado, ubicacion, fecha_ingreso)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, cantidad, estado, ubicacion, fecha_ingreso))
    conexion.commit()
    conexion.close()

def consultar_materiales():
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM materiales")
    registros = cursor.fetchall()
    conexion.close()
    return registros

def actualizar_material(id, nombre, cantidad, estado, ubicacion, fecha_ingreso):
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()
    cursor.execute("""
        UPDATE materiales
        SET nombre=?, cantidad=?, estado=?, ubicacion=?, fecha_ingreso=?
        WHERE id=?
    """, (nombre, cantidad, estado, ubicacion, fecha_ingreso, id))
    conexion.commit()
    conexion.close()

def eliminar_material(id):
    conexion = sqlite3.connect("materiales.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM materiales WHERE id = ?", (id,))
    conexion.commit()
    conexion.close()
    print(" El material ha sido eliminado correctamente")

crear_tabla()
  