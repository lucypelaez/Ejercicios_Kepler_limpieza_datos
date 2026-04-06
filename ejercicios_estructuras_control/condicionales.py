dias_prestamo = 31
limite_normal = 21
limite_extendido = 30

if dias_prestamo <= limite_normal:
    estado = "A tiempo"
    penalizacion = 0

elif dias_prestamo <= limite_extendido:
    estado = "Retraso leve"
    penalizacion = 2 

else:
    dias_retraso = dias_prestamo - limite_normal
    estado = "Retraso grave"
    penalizacion = dias_retraso * 2.00

print(f"Estado: {estado}")
print(f"Días de préstamo: {dias_prestamo}")
print(f"Penalización: {penalizacion} días")
print("\n" + "="*30)
print("="*30)