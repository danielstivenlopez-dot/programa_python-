# --------------------------------------------
# Fase 5 - Evaluación Final POA
# Problema 5
# Autor: Daniel Stiven López
# --------------------------------------------

# Matriz con los recursos y horas trabajadas
recursos = [
    ["Carlos", 8, 8, 9, 8, 9],
    ["Laura", 8, 8, 8, 8, 8],
    ["Andrés", 7, 7, 8, 7, 7],
    ["Sofía", 9, 9, 8, 9, 9]
]

# Función para calcular el total de horas y clasificar la jornada
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


print("=" * 50)
print("REPORTE DE HORAS TRABAJADAS")
print("=" * 50)

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print(f"\nRecurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")

print("\nFin del reporte.")