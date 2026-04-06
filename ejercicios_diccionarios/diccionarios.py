# 1. La Fuente de Datos (Estructura Inicial)
# Primero, tenemos una lista de diccionarios llamada prestamos.
# Cada diccionario representa un libro prestado con su categoría y la cantidad de días que estuvo fuera.

# Datos de biblioteca: 
prestamos = [
    {"id": 1, "categoria": "Ficción", "dias": 15},
    {"id": 2, "categoria": "Ensayo", "dias": 22},
    {"id": 3, "categoria": "Ficción", "dias": 18},
    {"id": 4, "categoria": "Cómic", "dias": 30},
    {"id": 5, "categoria": "Ensayo", "dias": 25},
    {"id": 6, "categoria": "Ficción", "dias": 12}
]

# Creamos un diccionario vacío. Aquí es donde iremos guardando los resultados. 
# La clave será el nombre de la categoría (ej. "Ficción") y el valor será otro diccionario con los acumuladores (total, suma, máximo y mínimo).

# Agrupar por categoría
estadisticas = {}

# El código recorre cada préstamo uno por uno (for prestamo in prestamos:).

for prestamo in prestamos:
    categoria = prestamo["categoria"]
    dias = prestamo["dias"]
    
    if categoria not in estadisticas: # Verificación de Categoría Nueva/ Si es la primera vez que el programa ve una categoría (por ejemplo, "Cómic"), crea una "ficha" con valores iniciales.
        estadisticas[categoria] = {
            "total": 0,
            "suma_dias": 0,
            "max_dias": dias,
            "min_dias": dias
        }

# Actualización de Datos (Acumulación)

# Independientemente de si la categoría es nueva o ya existía, el código actualiza los valores:

# total += 1: Cuenta cuántos libros hay en esa categoría.
# suma_dias += dias: Suma todos los días para luego calcular el promedio.
# max() y min(): Comparan el valor actual con el que ya estaba guardado y se quedan con el más alto o el más bajo, respectivamente.

    estadisticas[categoria]["total"] += 1
    estadisticas[categoria]["suma_dias"] += dias
    estadisticas[categoria]["max_dias"] = max(estadisticas[categoria]["max_dias"], dias)
    estadisticas[categoria]["min_dias"] = min(estadisticas[categoria]["min_dias"], dias)

# Mostrar resultados
for categoria, datos in estadisticas.items():
    promedio = datos["suma_dias"] / datos["total"]
    print(f"\n{categoria}:")
    print(f"  Total préstamos: {datos['total']}")
    print(f"  Promedio días: {promedio:.1f}")
    print(f"  Máximo: {datos['max_dias']} días")
    print(f"  Mínimo: {datos['min_dias']} días")
