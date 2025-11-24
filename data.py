import json
import os
from datetime import datetime

archivo = "basededatos.json"

def fechas():
    fecha = datetime.now().strftime("%d/%m/%y")
    return fecha

productos = [
    {"id":1, "nombre":"Laptop", "marca":"Dell", "precio":1500, "cantidad":10, "categoria":"Computadoras", "fecha_ingreso":fechas()},
    {"id":2, "nombre":"Smartphone", "marca":"Samsung", "precio":800, "cantidad":20, "categoria":"Telefonos", "fecha_ingreso":fechas()},
    {"id":3, "nombre":"Tablet", "marca":"Apple", "precio":600, "cantidad":15, "categoria":"Tabletas", "fecha_ingreso":fechas()},
    {"id":4, "nombre":"Monitor", "marca":"LG", "precio":300, "cantidad":8, "categoria":"Accesorios", "fecha_ingreso":fechas()},
    {"id":5, "nombre":"Impresora", "marca":"HP", "precio":200, "cantidad":5, "categoria":"Accesorios", "fecha_ingreso":fechas()}
]

ventas = []

def guardar_productos():
    
    data = ({"productos": productos, "ventas": ventas})

    try:
        with open(archivo, "w", encoding="utf-8") as file:
            json.dump(data, file, ident=4, ensure_ascii=False)
        print("\nguardado con exito")
    except:
        print("error al guardar")

def cargar_datos():
    global productos, ventas

    if not os.path.exists(archivo):
        return

    try: 
        with open(archivo, "r", encoding="utf-8") as file:
            data = json.load(file)
            productos.clear()
            ventas.clear()
            productos.extend(data.get("productos", []))
            ventas.extend(data.get("ventas", []))
            print("datos cargados en la base de datos")

    except:
        print("error al cargar los datos")


def generarID():

    if not productos:
        return 1
    
    try: 
        IDmayor=max(p.get("id", 0) for p in productos)
        return IDmayor + 1
    except:
        return len(productos) + 1