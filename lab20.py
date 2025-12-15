import math

# EJ 1
def calcular_salario():
    print("\nEj 1")

    salario_base = float(input("Salario base: "))
    horas_extras = float(input("Horas extras: "))
    pago_hora_extra = float(input("Pago por hora extra: "))
    bono = float(input("Bono: "))
    afp = float(input("AFP (%): "))
    salud = float(input("Salud (%): "))

    salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
    descuento_afp = salario_base * afp / 100
    descuento_salud = salario_base * salud / 100
    descuentos_totales = descuento_afp + descuento_salud
    salario_neto = salario_bruto - descuentos_totales

    print("\nSalario bruto:", salario_bruto)
    print("Descuentos totales:", descuentos_totales)
    print("Salario neto:", salario_neto)


# EJ 2
def impuestos_progresivos():
    print("\n Ej 2")

    ingreso_mensual = float(input("Ingreso mensual: "))
    ingreso_anual = ingreso_mensual * 14

    tramos = [
        (20000, 0.00),
        (50000, 0.10),
        (100000, 0.20),
        (math.inf, 0.30)
    ]
    impuesto_total = 0
    ingreso_restante = ingreso_anual
    limite_anterior = 0

    print("\nImpuesto por tramo:")

    for limite, tasa in tramos:
        if ingreso_restante <= 0:
            break
        tramo = min(limite - limite_anterior, ingreso_restante)
        impuesto_tramo = tramo * tasa
        impuesto_total += impuesto_tramo
        ingreso_restante -= tramo

        print(f"[{limite_anterior} - {limite}] -> {impuesto_tramo}")
        limite_anterior = limite
    tasa_efectiva = (impuesto_total / ingreso_anual) * 100

    print("\nIngreso anual:", ingreso_anual)
    print("Total impuestos:", impuesto_total)
    print("Tasa efectiva real:", tasa_efectiva, "%")


# EJ 3
def matriz_espiral():
    print("\n Ej 3")

    while True:
        n = int(input("Ingrese N (>=3): "))
        if n >= 3:
            break

    matriz = [[0] * n for _ in range(n)]

    num = 1
    top, bottom, left, right = 0, n - 1, 0, n - 1

    while num <= n * n:
        for i in range(left, right + 1):
            matriz[top][i] = num
            num += 1
        top += 1
        for i in range(top, bottom + 1):
            matriz[i][right] = num
            num += 1
        right -= 1
        for i in range(right, left - 1, -1):
            matriz[bottom][i] = num
            num += 1
        bottom -= 1
        for i in range(bottom, top - 1, -1):
            matriz[i][left] = num
            num += 1
        left += 1
    for fila in matriz:
        print(fila)


# EJ 4
def normalizar(lista, modo):
    print ("\nEj 4")
    if not lista:
        raise ValueError("Lista vacía")

    if modo == "minmax":
        minimo = min(lista)
        maximo = max(lista)
        if maximo == minimo:
            raise ValueError("División por cero")
        return [(x - minimo) / (maximo - minimo) for x in lista]
    elif modo == "zscore":
        media = sum(lista) / len(lista)
        varianza = sum((x - media) ** 2 for x in lista) / len(lista)
        desviacion = math.sqrt(varianza)
        if desviacion == 0:
            raise ValueError("División por cero")
        return [(x - media) / desviacion for x in lista]
    elif modo == "unit":
        norma = math.sqrt(sum(x ** 2 for x in lista))
        if norma == 0:
            raise ValueError("División por cero")
        return [x / norma for x in lista]
    else:
        raise ValueError("Modo inválido")


# EJ 4.1
def normalizar_numpy(lista, modo):
    print ("\nEj 4 versión 2")
    import numpy as np

    v = np.array(lista, dtype=float)

    if modo == "minmax":
        return ((v - v.min()) / (v.max() - v.min())).tolist()
    elif modo == "zscore":
        return ((v - v.mean()) / v.std()).tolist()
    elif modo == "unit":
        return (v / np.linalg.norm(v)).tolist()
    else:
        raise ValueError("Modo inválido")


# EJ 5
def registro_estudiantes():
    print("\n Ej 5")
    estudiantes = []
    while True:
        print("\n--- MENÚ ESTUDIANTES ---")
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")

        opcion = input("Opción: ")
        if opcion == "1":
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            promedio = float(input("Promedio: "))
            estudiantes.append({
                "nombre": nombre,
                "edad": edad,
                "promedio": promedio
            })
        elif opcion == "2":
            for e in estudiantes:
                print(e)
        elif opcion == "3":
            mejor = max(estudiantes, key=lambda x: x["promedio"])
            print("Mejor estudiante:", mejor)
        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            for e in estudiantes:
                if e["nombre"].lower() == nombre.lower():
                    print(e)
        elif opcion == "5":
            nombre = input("Nombre a eliminar: ")
            estudiantes = [e for e in estudiantes if e["nombre"].lower() != nombre.lower()]
        elif opcion == "6":
            break
        else:
            print("Opción inválida")


# Menú para ejecutar
def menu():
    while True:
        print("\nLABORATORIO 20")
        print("1. Salario")
        print("2. Calculadora - Impuestos progresivos")
        print("3. Matriz ")
        print("4. Normalizador de datos")
        print("5. Registro estudiantes")
        print("6. Salir")

        op = input("Seleccione: ")
        if op == "1":
            calcular_salario()
        elif op == "2":
            impuestos_progresivos()
        elif op == "3":
            matriz_espiral()
        elif op == "4":
            print(normalizar([10, 20, 30], "minmax"))
            print(normalizar([10, 20, 30], "zscore"))
            print(normalizar([10, 20, 30], "unit"))
        elif op == "5":
            registro_estudiantes()
        elif op == "6":
            break
        else:
            print("Opción inválida")


menu()
