import math

class Jogo_da_Velha:
    def __init__(self):
        self.tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
        self.JOGADOR = 'X'
        self.BOT = 'O'

    def imprimir_ambiente(self):
        print(" ")
        for lin in self.tabuleiro:
            print(" | ".join(lin))
            print("-" * 9)
        print(" ")

    def imprimir_referencia(self):
        print("Posições disponíveis:")
        print(" ")
        num = 1
        for i in range(3):
            linha = []
            for j in range(3):
                linha.append(str(num))
                num += 1
            print(" | ".join(linha))
            print("-" * 9)
        print(" ")     

    def checar_vencedor(self, tabu):
        # Linhas e colunas
        for i in range(3):
            if tabu[i][0] == tabu[i][1] == tabu[i][2] != " ":
                return tabu[i][0]
            if tabu[0][i] == tabu[1][i] == tabu[2][i] != " ":
                return tabu[0][i]

        # Diagonais principal e invertida
        if tabu[0][0] == tabu[1][1] == tabu[2][2] != " ":
            return tabu[0][0]
        if tabu[0][2] == tabu[1][1] == tabu[2][0] != " ":
            return tabu[0][2]

        # Empate
        if self.tabuleiro_cheio(tabu):
            return "Empate"

        return None

    def tabuleiro_cheio(self, matriz):
        for linha in matriz:
            if " " in linha:
                return False
        return True

    def minimax(self, tabu, e_max, profundidade):
        vencedor = self.checar_vencedor(tabu)

        if vencedor == self.BOT:
            return 10 - profundidade
        if vencedor == self.JOGADOR:
            return profundidade - 10
        if vencedor == "Empate":
            return 0

        if e_max:
            melhor_val = -math.inf
            for i in range(3):
                for j in range(3):
                    if tabu[i][j] == " ":
                        tabu[i][j] = self.BOT
                        pontos = self.minimax(tabu, False, profundidade + 1)
                        tabu[i][j] = " "
                        melhor_val = max(pontos, melhor_val)
            return melhor_val
        else:
            melhor_val = math.inf
            for i in range(3):
                for j in range(3):
                    if tabu[i][j] == " ":
                        tabu[i][j] = self.JOGADOR
                        pontos = self.minimax(tabu, True, profundidade + 1)
                        tabu[i][j] = " "
                        melhor_val = min(pontos, melhor_val)
            return melhor_val

    def melhor_jogada_bot(self):
        melhor_val = -math.inf
        jogada = None

        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] == " ":
                    self.tabuleiro[i][j] = self.BOT
                    valor_jogada = self.minimax(self.tabuleiro, False, 0)
                    self.tabuleiro[i][j] = " "

                    if valor_jogada > melhor_val:
                        melhor_val = valor_jogada
                        jogada = (i, j)

        return jogada

    def Jogo(self):
        print("=== BEM-VINDO AO JOGO DA VELHA ===")
        print(" ")
        self.imprimir_referencia()
        escolha = input("Quem começa? (J = Jogador / B = Bot): ").strip().upper()
        
        
        if escolha == "B":
            jogada_bot = self.melhor_jogada_bot()
            if jogada_bot:
                self.tabuleiro[jogada_bot[0]][jogada_bot[1]] = self.BOT

        while True:
            self.imprimir_ambiente()
            res = self.checar_vencedor(self.tabuleiro)

            if res:
                if res == "Empate":
                    print("Jogo empatou")
                else:
                    print(f"Vencedor: {res}")
                break

            movi = input("Escolha uma posição (1-9): ").strip()

            try:
                pos = int(movi)
            except:
                print("Digite apenas um número inteiro.")
                continue

            if pos < 1 or pos > 9:
                print("Valores invalidos")
                continue

            linha, coluna = divmod(pos - 1, 3)  #Converte posição 1-9 em linha e coluna da matriz

            if self.tabuleiro[linha][coluna] != " ":
                print("Espaço ocupado! Escolha outro.")
                continue

            self.tabuleiro[linha][coluna] = self.JOGADOR

            if not self.checar_vencedor(self.tabuleiro):
                jogada_bot = self.melhor_jogada_bot()
                if jogada_bot:
                    self.tabuleiro[jogada_bot[0]][jogada_bot[1]] = self.BOT


if __name__ == "__main__":
    while True:
        jogo = Jogo_da_Velha()
        try:
            jogo.Jogo()
        except Exception as e:
            print(f"Erro: {e}")

        continuar = input("Se quiser continuar o jogo, digite S. Para sair, qualquer outra tecla: ").strip().upper()
        if continuar != "S":
            print("Encerrando o jogo...")
            break