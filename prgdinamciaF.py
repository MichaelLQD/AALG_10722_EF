import random

tipos_suelo = {
    0: ("Agua", None),
    1: ("Tierra", 1),
    2: ("Rocoso", 2.5),
    3: ("Arenoso", 3),
    4: ("Montañoso", 6),
    5: ("Arcilloso", 10)
}

matriz = []
n = 0
inicio = None
fin = None

def mostrar_tipos_suelo():
    print("\n=== Tipos de suelos en el mapa ===")
    print("Nro | Tipo de suelo | Costo de construccion por km")
    print("-----------------------------------------")
    for k, v in tipos_suelo.items():
        nombre, costo = v
        if costo is None:
            print(f"{k}   | {nombre:<12} | No se puede construir")
        else:
            print(f"{k}   | {nombre:<12} | S/ {costo:,} millones de soles")
    print()


def crear_matriz():
    global matriz, n
    n = int(input("Ingrese el tamaño del mapa(km): "))
    matriz = [[random.randint(0, 5) for _ in range(n)] for _ in range(n)]
    print("\nMapa generado correctamente\n")


def seleccionar_puntos():
    global inicio, fin, matriz, n

    if matriz == []:
        print("\nPrimero se debe generar el mapa (opicon 2).\n")
        return
    print("\nIngrese coordenadas: fila columna")
    inicio = tuple(map(int, input("Punto salida: ").split()))
    fin = tuple(map(int, input("Punto llegada: ").split()))

    xi, yi = inicio
    xf, yf = fin
    if matriz[xi][yi] == 0:
        print("\nEl punto sde salida es agua (0) no se puede comenzar elija otro\n")
        inicio = None
        return
    if matriz[xf][yf] == 0:
        print("\nEl punto de llegada es agua (0) no se puede comenzar elija otro\n")
        fin = None
        return
    if xf < xi or yf < yi:
        print("\nno es posible lelgar al punto\n")
        fin = None
        return
    print("\nPuntos registrados correctamente\n")

def mostrar_mapa():
    global matriz
    if matriz == []:
        print("\nPrimero se debe de generar el mapa (opcion 2).\n")
        return
    print("\n=== Mapa generado ===")
    for fila in matriz:
        print("  ".join(str(x) for x in fila))
    print()

def camino_mas_corto():
    global matriz, n, inicio, fin
    if matriz == []:
        print("\nPrimero se  debe de generar el mapa (opcion 2).\n")
        return
    if not inicio or not fin:
        print("\nDebe de seleccionar los puntos primero (opcion 3).\n")
        return

    xi, yi = inicio
    xf, yf = fin
    dp = [[float("inf")] * n for _ in range(n)]
    previo = [[None] * n for _ in range(n)]
    dp[xi][yi] = tipos_suelo[matriz[xi][yi]][1]
    for i in range(xi, n):
        for j in range(yi, n):
            if matriz[i][j] == 0:
                continue  
            costo_actual = tipos_suelo[matriz[i][j]][1]
            if costo_actual is None:  
                continue
            if i == xi and j == yi:
                continue
            arriba = dp[i-1][j] if i > xi else float("inf")
            izquierda = dp[i][j-1] if j > yi else float("inf")
            mejor = min(arriba, izquierda)

            if mejor < float("inf"):
                dp[i][j] = mejor + costo_actual
                previo[i][j] = (i-1, j) if mejor == arriba else (i, j-1)
    if dp[xf][yf] == float("inf"):
        print("\nNo existe un camino evitando agua (0).\n")
        return
    camino = []
    x, y = xf, yf

    while (x, y) != (xi, yi):
        camino.append((x, y))
        x, y = previo[x][y]
    camino.append((xi, yi))
    camino.reverse()

    print("\n=== Camino mas corto y economico ===")
    conteo_suelos = {k: 0 for k in tipos_suelo}

    for (x, y) in camino:
        conteo_suelos[matriz[x][y]] += 1
    print("\nTipos de suelo recorridos:")
    for k, v in tipos_suelo.items():
        nombre, _ = v
        if conteo_suelos[k] > 0:
            print(f"{nombre:<12}: {conteo_suelos[k]} veces")
    print(f"\nCosto total del recorrido: S/ {dp[xf][yf]:,} millones de soles\n")
    print("Mapa con el camino marcado mas carto:")
    for i in range(n):
        fila = ""
        for j in range(n):
            if (i, j) in camino:
                fila += f"({matriz[i][j]}) "
            else:
                fila += f" {matriz[i][j]}  "
        print(fila)
    print()

def menu():
    while True:
        print("============= MEnu  ===============")
        print("1. Mostrar informacion de tipos de suelo")
        print("2. Crear mapa  (tamaño en km)")
        print("3. Seleccionar puntos de partida y llegada")
        print("4. Mostrar mapa creado")
        print("5. Mostrar camino más corto")
        op = input("Seleccione una opción: ")
        if op == "1":
            mostrar_tipos_suelo()
        elif op == "2":
            crear_matriz()
        elif op == "3":
            seleccionar_puntos()
        elif op == "4":
            mostrar_mapa()
        elif op == "5":
            camino_mas_corto()
        else:
            print("\nopcion no valido ingrese otor\n")
menu()
