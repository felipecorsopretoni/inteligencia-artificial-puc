from random import randint
import time

#Questão1

SALA_SUJA = 1
SALA_LIMPA = 0
AGENTE = 'A'

def criar_ambiente():
    ambiente = []
    for numero_de_linhas in range(3):
        linha_de_salas = []
        for numero_de_colunas in range(3):
            estados_sala = randint(0,1)
            linha_de_salas.append(estados_sala)
        ambiente.append(linha_de_salas)
    return ambiente

def mostrar_na_tela(ambiente):
    for linhas_de_salas in ambiente:
        print(linhas_de_salas)
    print("\n")

def todas_limpas(ambiente):
    for linhas_de_salas in ambiente:
        for estado_da_sala in linhas_de_salas:
            if estado_da_sala == SALA_SUJA:
                return False
    return True
    
def aspirador(ambiente):
    indice_linha = 0
    indice_coluna = 0

    while not todas_limpas(ambiente):
        estado_inicial = ambiente[indice_linha][indice_coluna]
        ambiente[indice_linha][indice_coluna] = AGENTE
        time.sleep(0.2)
        mostrar_na_tela(ambiente)
        if estado_inicial == SALA_SUJA:
            ambiente[indice_linha][indice_coluna] = SALA_LIMPA
        else:
            ambiente[indice_linha][indice_coluna] = estado_inicial
        
        pra_onde_vai = randint(0, 3) # 0=cima, 1=baixo, 2=direita, 3=esquerda

        if pra_onde_vai == 0 and indice_linha > 0:
            indice_linha = indice_linha - 1
        
        if pra_onde_vai == 1 and indice_linha < 2:
            indice_linha = indice_linha + 1

        if pra_onde_vai == 2 and indice_coluna < 2:
            indice_coluna = indice_coluna + 1

        if pra_onde_vai == 3 and indice_coluna > 0:
            indice_coluna = indice_coluna - 1

    return ambiente





aspirador(criar_ambiente())