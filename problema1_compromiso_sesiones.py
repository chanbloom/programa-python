"""
Fundamentos de Programación (213022) - Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes

Formato de cada fila de la matriz:
[ID del Cliente, Duración de la sesión (segundos), Número de clics]
"""


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según duración (s) y número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """Recorre la matriz y muestra el ID del cliente con su clasificación."""
    print("=" * 40)
    print("INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-" * 40)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<15}")

    print("=" * 40)


def main():
    # Matriz: [ID del Cliente, Duración (s), Clics]
    sesiones = [
        [101, 240, 12],   # Alto
        [102, 45, 10],    # Bajo (duración < 60)
        [103, 120, 5],    # Medio
        [104, 300, 2],    # Bajo (clics < 3)
        [105, 200, 8],    # Medio (clics no es > 8)
        [106, 90, 9],     # Medio
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
