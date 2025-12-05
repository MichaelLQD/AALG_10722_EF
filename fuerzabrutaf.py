import random

tipos_suelo = {
    0: ("Agua", None),
    1: ("Tierra", 1),
    2: ("Rocoso", 2.5),
    3: ("Arenoso", 3),
    4: ("Montañoso", 6),
    5: ("Arcilloso", 10)
}

matriz = None
n = None
inicio = None
fin = None
movimientos = [(-1,0),(1,0),(0,-1),(0,1)]

def mostrar_tipos_suelo():
    print("\nTipos de suelo y sus costo")
    print("\nNro | Tipo de suelo     | Costo de construccion por km\n")
    for nr, tp in tipos_suelo.items():
        nombre, costo = tp
        costo_txt = "No se puede construir" if costo is None else f"{costo} millones d soles"
        print(f" {nr} | {nombre}          | {costo_txt}") 
    print()

def crear_matriz():
    global matriz, n
    matriz =[]
    n = int(input("Ingrese el tamaño del mapa (km): "))
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(random.randint(0, 5))
        matriz.append(fila)
    print("\nMapa creado correctamente\n")

def seleccionar_puntos():
    global inicio, fin
    if matriz is None:
        print("\nPrimero se debe de crear el mapa\n")
        return
    print("Coordenadas entre 0 y", n-1)
    salida = input("Punto de partida (fila columna): ")
    partesi = salida.split()
    filai = int(partesi[0])
    columnai = int(partesi[1])
    inicio = (filai, columnai)
    llegada = input("Punto de llegada (fila columna): ")
    partesf = llegada.split()
    filaf = int(partesf[0])
    columnaf = int(partesf[1])
    fin = (filaf, columnaf)
    if tipos_suelo[matriz[inicio[0]][inicio[1]]][1] is None:
        print("\nEl punto de salida está en el agua, no se puede iniciar elija otro lugar\n")
        inicio = None
        return
    if tipos_suelo[matriz[fin[0]][fin[1]]][1] is None:
        print("\nEl punto de llegada está en el agua, no se puede iniciar elija otro lugar\n")
        fin = None
        return
    print("\nPuntos seleccionados correctamente\n")

def mostrar_mapa():
    if matriz is None:
        print("\nPrimero se debe creae el mapa\n")
        return
    print("\nMapa Generado para la construccion:")
    for fila in matriz:
        elementos = [str(x) for x in fila]
        linea = "  ".join(elementos)
        print(linea)
    print()

def fuerza_bruta_camino():
    if matriz is None or inicio is None or fin is None:
        print("\nDebe haber un mapa creado y puntos establecidso\n")
        return
    mejor_camino = None
    mejor_suma = float("inf")
    def backtrack(x, y, camino, costo_actual, visitado):
        nonlocal mejor_camino, mejor_suma
        if (x, y) == fin:
            if costo_actual < mejor_suma:
                mejor_suma = costo_actual
                mejor_camino = camino[:]
            return
        for dx, dy in movimientos:
            nx, ny = x + dx, y + dy

            if 0 <= nx < n and 0 <= ny < n:
                suelo = matriz[nx][ny]
                nombre, costo = tipos_suelo[suelo]
                if costo is not None and (nx, ny) not in visitado:
                    visitado.add((nx, ny))
                    camino.append((nx, ny))
                    backtrack(nx, ny, camino, costo_actual + costo, visitado)
                    camino.pop()
                    visitado.remove((nx, ny))

    fila, col = inicio
    costo_ini = tipos_suelo[matriz[fila][col]][1]
    visitado = set([inicio])
    backtrack(fila, col, [inicio], costo_ini, visitado)

    if mejor_camino:
        print("\nCamino mas corto y economico:")
        print("Costo total:", f"{mejor_suma} millones de soles")
        contador = {k: 0 for k in tipos_suelo.keys()}
        for (x, y) in mejor_camino:
            contador[matriz[x][y]] += 1
        print("\nTipos de suelos recorridos:")
        for tipo, c in contador.items():
            if c > 0:
                nombre, _ = tipos_suelo[tipo]
                print(f"- {nombre}: {c} km")
        print("\nMapa mas corto encontrado:")
        mapa_marcado = [[str(matriz[i][j]) for j in range(n)] for i in range(n)]
        for (x, y) in mejor_camino:
            mapa_marcado[x][y] = f"({matriz[x][y]})"
        for fila in mapa_marcado:
            print(" ".join(f"{c:>4}" for c in fila))
        print()
    else:
        print("\nNo hay camino posible\n")

def menu():
    while True:
        print("===== MENÚ PRINCIPAL =====")
        print("1. Mostrar informacion de tipos de suelo")
        print("2. Crear mapa (tamaño en km)")
        print("3. Seleccionar puntos de partida y llegada")
        print("4. Mostrar mapa creado")
        print("5. Mostrar camino más corto con costo minimo")
        op = input("Seleccione una opcion: ")
        if op == "1":
            mostrar_tipos_suelo()
        elif op == "2":
            crear_matriz()
        elif op == "3":
            seleccionar_puntos()
        elif op == "4":
            mostrar_mapa()
        elif op == "5":
            fuerza_bruta_camino()
        else:
            print("\nOpción inválida.\n")
menu()