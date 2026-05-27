# ESTUDIANTE: MARTA ELENA GONZALEZ DUQUE
# GRUPO: 213022_176
# PROGRAMA: INGENIERIA DE SISTEMAS
# CODIGO FUENTE: AUTORIA PROPIA
# PROBLEMA #5 FASE 5


def procesar_horarios_empleados(matriz_datos, umbral_horas=40):
    resultados = []

    for fila in matriz_datos:
        nombre = fila[0]
        total_horas = sum(fila[1:])
        if total_horas > umbral_horas:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
        resultados.append(
            {
                "nombre": nombre,
                "total_horas": total_horas,
                "clasificacion": clasificacion,
            }
        )
    return resultados


matriz_empleados = []
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
TOTAL_EMPLEADOS = 4
print("\n")
print("REGISTRO DE HORAS DE LOS EMPLEADOS")

for i in range(TOTAL_EMPLEADOS):
    print(f"\nEmpleado #{i + 1}:")
    while True:
        nombre = input("Ingrese el nombre del empleado: ").strip()
        if nombre:
            break
        print("  El nombre no puede estar vacío. Intente de nuevo.")

    fila_empleado = [nombre]

    for dia in DIAS_SEMANA:
        while True:
            try:
                horas = float(input(f"  Horas trabajadas el {dia}: "))
                if horas >= 0:
                    fila_empleado.append(horas)
                    break
                else:
                    print(
                        "  Por favor, ingrese un número de horas mayor o igual a cero."
                    )
            except ValueError:
                print("  Entrada inválida. Asegúrese de ingresar un número.")

    matriz_empleados.append(fila_empleado)

Informe_horarios = procesar_horarios_empleados(matriz_empleados)

print("\n")
print(f"{'EMPLEADO':<20} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN':<15}")
print("\n")

for recurso in Informe_horarios:
    print(
        f"{recurso['nombre']:<20} | {recurso['total_horas']:<12.1f} | {recurso['clasificacion']:<15}"
    )
