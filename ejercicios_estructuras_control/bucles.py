dias_prestamo = [15, 20, 22, 23, 21, 25, 16, 12, 10, 11, 13]
limite_dias = 21

prestamos_a_tiempo = 0
prestamos_retraso = 0
total_dias_retraso = 0

print("--- Resumen de Devoluciones ---")

for dias in dias_prestamo:
    if dias <= limite_dias:
        prestamos_a_tiempo += 1
        print(f"Días: {dias} | ¡Eres un lector comprometido!")
    else:
        prestamos_retraso += 1
        dias_extra = dias - limite_dias
        total_dias_retraso += dias_extra
        print(f"Días: {dias} | Penalización por retraso de {dias_extra} día(s).")

# --- Estadísticas Finales ---
print("\n" + "="*30)
print(f"Total de préstamos: {len(dias_prestamo)}")
print(f"Préstamos a tiempo: {prestamos_a_tiempo}")
print(f"Préstamos con retraso: {prestamos_retraso}")
print(f"Total días de retraso acumulados: {total_dias_retraso}")

if prestamos_retraso > 0:
    promedio_retraso = total_dias_retraso / prestamos_retraso
    print(f"Promedio de días de retraso: {promedio_retraso:.2f}")
print("="*30)