from math import sqrt
from client import obtener_estaciones

PRODUCTOS = {
    "93": "93",
    "95": "95",
    "97": "97",
    "diesel": "DI",
    "kerosene": "KE",
    "glp": "GLP"
}

def calcular_distancia(lat1, lon1, lat2, lon2):
    return sqrt((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2)

def obtener_precio(estacion, producto):
    clave = PRODUCTOS.get(producto)
    precios = estacion.get("precios", {})
    datos = precios.get(clave)
    if datos is None:
        return None
    try:
        return float(datos["precio"])
    except:
        return None

def formatear_estacion(estacion, distancia, producto):
    ubicacion = estacion.get("ubicacion", {})
    distribuidor = estacion.get("distribuidor", {})
    servicios = estacion.get("servicios", {})
    tiene_tienda = servicios.get("Tienda de conveniencia", False)

    precios_formateados = []
    for nombre, datos in estacion.get("precios", {}).items():
        precios_formateados.append({
            "producto": nombre,
            "precio": datos.get("precio"),
            "fecha": datos.get("fecha_actualizacion")
        })

    precio_producto = obtener_precio(estacion, producto)

    return {
        "id": estacion.get("codigo"),
        "compania": distribuidor.get("marca"),
        "direccion": ubicacion.get("direccion"),
        "comuna": ubicacion.get("nombre_comuna"),
        "region": ubicacion.get("nombre_region"),
        "latitud": float(ubicacion.get("latitud", 0)),
        "longitud": float(ubicacion.get("longitud", 0)),
        "distancia(lineal)": round(distancia, 4),
        f"precio_{producto}": precio_producto,
        "precios": precios_formateados,
        "tiene_tienda": tiene_tienda
    }

def buscar_estacion(lat, lng, producto, store=False, cheapest=False):
    estaciones = obtener_estaciones()

    if producto not in PRODUCTOS:
        raise ValueError(f"Producto '{producto}' no válido. Use: {list(PRODUCTOS.keys())}")

    candidatas = []
    for e in estaciones:
        precio = obtener_precio(e, producto)
        if precio is None:
            continue

        if store:
            servicios = e.get("servicios", {})
            if not servicios.get("Tienda de conveniencia", False):
                continue
        try:
            ubicacion = e.get("ubicacion", {})
            dist = calcular_distancia(
                lat, lng,
                float(ubicacion["latitud"]),
                float(ubicacion["longitud"])
            )
            candidatas.append((e, dist, precio))
        except:
            continue

    if not candidatas:
        raise ValueError("No se encontraron estaciones con los criterios indicados")

    if not cheapest:
        candidatas.sort(key=lambda x: x[1])
        ganadora, distancia, _ = candidatas[0]
        return formatear_estacion(ganadora, distancia, producto)

    candidatas.sort(key=lambda x: x[1])
    cercanas = candidatas[:20]
    cercanas.sort(key=lambda x: x[2])
    ganadora, distancia, _ = cercanas[0]
    return formatear_estacion(ganadora, distancia, producto)