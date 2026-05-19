"""
Problema 5 - Cálculo de horas semanales

Este programa registra las horas trabajadas por un equipo durante
la semana, calcula el total de horas por cada recurso y clasifica
su jornada laboral como "Sobretiempo" o "Horario Estándar".
"""

def calcular_jornada(horas):
    """
    Calcula el total de horas semanales y clasifica la jornada laboral.

    Parámetros:
        horas (list): Lista con las horas trabajadas de lunes a viernes.

    Retorna:
        tuple: Total de horas trabajadas y clasificación de la jornada.
    """
    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


# Matriz de datos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 9, 8, 9, 8, 8],
    ["Andrés", 7, 8, 7, 8, 7],
    ["María", 10, 9, 8, 9, 8]
]

# Encabezado del informe
print("INFORME DE HORAS SEMANALES")
print("-" * 50)
print("Recurso\t\tTotal Horas\tClasificación")
print("-" * 50)

# Recorrido de la matriz
for recurso in recursos:
    nombre = recurso[0]
    horas_trabajadas = recurso[1:]

    total, clasificacion = calcular_jornada(horas_trabajadas)

    print(f"{nombre}\t\t{total}\t\t{clasificacion}")

print("-" * 50)