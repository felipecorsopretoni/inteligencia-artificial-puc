matriz = [
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
]

def mostrar_tabuleiro(m):
    for linha in m:
        print(" | ".join(linha))
        print("-"*9)

def userjoga(matriz):
    x = int(input("Escolha a linha (0-2): "))
    y = int(input("Escolha a coluna (0-2): "))
    if x not in range(3) or y not in range(3):
        print("Posição inválida!")
        userjoga(matriz)
    elif matriz[x][y] != " ":
        print("Esse espaço já está sendo usado!")
        userjoga(matriz)
    else:
        matriz[x][y] = "X"
        mostrar_tabuleiro(matriz)

def robojoga(matriz):
    # 1. Tenta vencer
    for linha in range(3):
        for coluna in range(3):
            if matriz[linha][coluna] == " ":
                matriz[linha][coluna] = "O"
                if verificar_vencedor(matriz) == "O":
                    print("Robô jogou!")
                    mostrar_tabuleiro(matriz)
                    return
                matriz[linha][coluna] = " "

    # 2. Bloqueia o user
    for linha in range(3):
        for coluna in range(3):
            if matriz[linha][coluna] == " ":
                matriz[linha][coluna] = "X"
                if verificar_vencedor(matriz) == "X":
                    matriz[linha][coluna] = "O"
                    print("Robô jogou!")
                    mostrar_tabuleiro(matriz)
                    return
                matriz[linha][coluna] = " "

    # 3. Centro
    if matriz[1][1] == " ":
        matriz[1][1] = "O"
        print("Robô jogou!")
        mostrar_tabuleiro(matriz)
        return
    

    # 4. Cantos
    for (linha, coluna) in [(0,0),(0,2),(2,0),(2,2)]:
        if matriz[linha][coluna] == " ":
            matriz[linha][coluna] = "O"
            print("Robô jogou!")
            mostrar_tabuleiro(matriz)
            return

    # 5. Qualquer espaço livre
    for linha in range(3):
        for coluna in range(3):
            if matriz[linha][coluna] == " ":
                matriz[linha][coluna] = "O"
                print("Robô jogou!")
                mostrar_tabuleiro(matriz)
                return

def verificar_vencedor(matriz):
    for i in range(3):
        if matriz[i][0] == matriz[i][1] == matriz[i][2] != " ":
            return matriz[i][0]
    for j in range(3):
        if matriz[0][j] == matriz[1][j] == matriz[2][j] != " ":
            return matriz[0][j]
    if matriz[0][0] == matriz[1][1] == matriz[2][2] != " ":
        return matriz[0][0]
    if matriz[0][2] == matriz[1][1] == matriz[2][0] != " ":
        return matriz[0][2]
    return None

def tabuleiro_cheio(matriz):
    for linha in matriz:
        if " " in linha:
            return False
    return True

def jogar():
    mostrar_tabuleiro(matriz)

    while True:
        userjoga(matriz)

        if verificar_vencedor(matriz) == "X":
            print("Você venceu!")
            break
        if tabuleiro_cheio(matriz):
            print("Empate!")
            break

        robojoga(matriz)

        if verificar_vencedor(matriz) == "O":
            print("O robô venceu!")
            break
        if tabuleiro_cheio(matriz):
            print("Empate!")
            break

jogar()