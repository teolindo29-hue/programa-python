# Fase 5 - Evaluación Final POA
# Fundamentos de Programación
# Problema 5: Horas trabajadas por un equipo durante la semana
# Eliseo Rivas E.

def calcular_jornada(horas):
    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo_trabajo = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Ana", 9, 8, 9, 8, 9],
    ["Pedro", 7, 8, 7, 8, 7],
    ["Luisa", 10, 9, 8, 9, 8]
]

print("INFORME DE HORAS SEMANALES")
print("-" * 45)
print("Nombre\t\tTotal Horas\tClasificación")
print("-" * 45)

for recurso in equipo_trabajo:
    nombre = recurso[0]
    horas_semana = recurso[1:6]

    total, clasificacion = calcular_jornada(horas_semana)

    print(f"{nombre}\t\t{total}\t\t{clasificacion}")