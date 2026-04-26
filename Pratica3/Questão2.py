from random import randint
import time
import math

#Questão2

SALA_SUJA = 1
SALA_LIMPA = 0
AGENTE = 'A'
AGENTEB = 'B'

def criar_ambiente():
    ambienteA = []
    ambienteB = []
    for numero_de_linhas in range(5):
        linha_de_salas_A = []
        linha_de_salas_B = []
        for numero_de_colunas in range(5):
            ambienteA_estado_sala = randint(0, 1)
            ambienteB_estado_sala = ambienteA_estado_sala
            linha_de_salas_A.append(ambienteA_estado_sala)
            linha_de_salas_B.append(ambienteB_estado_sala)
        ambienteA.append(linha_de_salas_A)
        ambienteB.append(linha_de_salas_B)
    return ambienteA, ambienteB

def mostrar_na_tela(ambienteA, ambienteB):
    for linha_A, linha_B in zip(ambienteA, ambienteB):
        print(linha_A, "   ", linha_B)
    print("\n")

def todas_limpas(ambienteA, ambienteB):
    for linhas_de_salas_A, linhas_de_salas_B in zip(ambienteA, ambienteB):
        for estado_da_sala_A, estado_da_sala_B in zip(linhas_de_salas_A, linhas_de_salas_B):
            if estado_da_sala_A == SALA_SUJA or estado_da_sala_B == SALA_SUJA:
                return False
    return True



def sala_suja_mais_proxima(ambienteB, indice_linhaB, indice_colunaB):
    menor_distancia = float('inf')
    sala_mais_proxima = None

    for numero_de_linhas in range(5):
        for numero_de_colunas in range(5):
            if ambienteB[numero_de_linhas][numero_de_colunas] == SALA_SUJA:

                distancia = math.sqrt(
                    (numero_de_linhas - indice_linhaB) ** 2 +
                    (numero_de_colunas - indice_colunaB) ** 2
                )

                if distancia < menor_distancia:
                    menor_distancia = distancia
                    sala_mais_proxima = (numero_de_linhas, numero_de_colunas)

    return sala_mais_proxima
    
def aspirador(ambienteA, ambienteB):
    indice_linhaA = 2
    indice_colunaA = 2
    indice_linhaB = 2
    indice_colunaB = 2
    contadorA = 0
    contadorB = 0
    contador_de_sujos = 0
    taxa_de_eficienciaA = 0
    taxa_de_eficienciaB = 0

    for numero_de_linhas in range(5):                                      
            for numero_de_colunas in range(5):
                if ambienteA[numero_de_linhas][numero_de_colunas] == SALA_SUJA:
                    contador_de_sujos = contador_de_sujos + 1


    while not todas_limpas(ambienteA, ambienteB):

        # ── Agente A (aleatório) ──────────────────────
        estado_inicialA = ambienteA[indice_linhaA][indice_colunaA]
        ambienteA[indice_linhaA][indice_colunaA] = AGENTE

        # ── Agente B (reativo) ───────────────────────
        estado_inicialB = ambienteB[indice_linhaB][indice_colunaB]
        ambienteB[indice_linhaB][indice_colunaB] = AGENTEB

        time.sleep(0.2)
        mostrar_na_tela(ambienteA, ambienteB)

        # ── Limpa ou restaura A ───────────────────────
        if estado_inicialA == SALA_SUJA:
            ambienteA[indice_linhaA][indice_colunaA] = SALA_LIMPA
        else:
            ambienteA[indice_linhaA][indice_colunaA] = estado_inicialA

        # ── Limpa ou restaura B ───────────────────────
        if estado_inicialB == SALA_SUJA:
            ambienteB[indice_linhaB][indice_colunaB] = SALA_LIMPA
        else:
            ambienteB[indice_linhaB][indice_colunaB] = estado_inicialB

        # ── Move Agente A (aleatório) ─────────────────
        pra_onde_vai = randint(0, 3)

        if pra_onde_vai == 0 and indice_linhaA > 0:
            indice_linhaA = indice_linhaA - 1
            contadorA += 1

        if pra_onde_vai == 1 and indice_linhaA < 4:
            indice_linhaA = indice_linhaA + 1
            contadorA += 1

        if pra_onde_vai == 2 and indice_colunaA < 4:
            indice_colunaA = indice_colunaA + 1
            contadorA += 1

        if pra_onde_vai == 3 and indice_colunaA > 0:
            indice_colunaA = indice_colunaA - 1
            contadorA += 1

        # ── Move Agente B (em direção à suja mais próxima) ───
        destino = sala_suja_mais_proxima(ambienteB, indice_linhaB, indice_colunaB)

        if destino is not None:
            linha_destino, coluna_destino = destino

            if indice_linhaB < linha_destino:
                indice_linhaB = indice_linhaB + 1
                contadorB += 1
            elif indice_linhaB > linha_destino:
                indice_linhaB = indice_linhaB - 1
                contadorB += 1
            elif indice_colunaB < coluna_destino:
                indice_colunaB = indice_colunaB + 1
                contadorB+= 1
            elif indice_colunaB > coluna_destino:
                indice_colunaB = indice_colunaB - 1
                contadorB += 1

    taxa_de_eficienciaA = contador_de_sujos / contadorA
    taxa_de_eficienciaB = contador_de_sujos / contadorB

    print("Salas sujas no início:", contador_de_sujos)
    print("Movimentos do Agente A:", contadorA)
    print("Movimentos do Agente B:", contadorB)
    print("Taxa de Eficiência A:", taxa_de_eficienciaA)
    print("Taxa de Eficiência B:", taxa_de_eficienciaB)


    

    return ambienteA, ambienteB


ambienteA, ambienteB = criar_ambiente()
aspirador(ambienteA, ambienteB) 





