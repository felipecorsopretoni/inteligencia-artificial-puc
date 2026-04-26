#!/usr/bin/env python
# coding: utf-8

# ==========================================================
# Inteligência Artificial e Aprendizado de Máquina - Prática 02
# ==========================================================

import math
import random
import matplotlib.pyplot as plt
import matplotlib.pylab as pylab

params = {'legend.fontsize': 15,
          'figure.figsize': (10,5),
          'axes.labelsize': 15,
          'axes.titlesize': 15,
          'xtick.labelsize': 12,
          'ytick.labelsize': 12}

pylab.rcParams.update(params)


# FUNÇÃO DISTÂNCIA EUCLIDIANA

def distancia(p, q):
    return math.sqrt((q[0] - p[0])**2 + (q[1] - p[1])**2)


# QUESTÃO 1

dots_1 = [(random.random() * 2.0, random.random() * 2.0) for _ in range(10)]
dots_2 = [((random.random() * 2.0) + 2.0, (random.random() * 2.0) + 2.0) for _ in range(10)]

newdot = ((random.random() * 2.0) + 1.0, (random.random() * 2.0) + 1.0)

r = 0.3

contador_azul = 0
contador_vermelho = 0

for p in dots_1:
    if distancia(newdot, p) <= r:
        contador_azul += 1

for p in dots_2:
    if distancia(newdot, p) <= r:
        contador_vermelho += 1

print("\n========== QUESTÃO 1 ==========")
print("Azuis dentro do raio:", contador_azul)
print("Vermelhos dentro do raio:", contador_vermelho)

if contador_azul > contador_vermelho:
    print("Classificação: COMÉDIA")
else:
    print("Classificação: DRAMA")

# Gráfico Questão 1

for i in range(len(dots_1)):
    plt.plot(dots_1[i][0], dots_1[i][1], c='blue', marker='o')
    plt.plot(dots_2[i][0], dots_2[i][1], c='red', marker='o')

plt.plot(newdot[0], newdot[1], c='yellow', marker='s', markersize=12)

# CÍRCULO DO RAIO
circle = plt.Circle((newdot[0], newdot[1]), r, color='green', fill=False)
plt.gca().add_patch(circle)

plt.title("Questão 1 - Comédia vs Drama")
plt.legend(['Comédia','Drama','Novo Cliente'])
plt.show()


# QUESTÃO 2

def classificar_cliente(ponto, grupo1, grupo2, r):

    contador1 = 0
    contador2 = 0

    for p in grupo1:
        if distancia(ponto, p) <= r:
            contador1 += 1

    for p in grupo2:
        if distancia(ponto, p) <= r:
            contador2 += 1

    if contador1 > contador2:
        return "Comédia"
    else:
        return "Drama"

raio_usuario = float(input("\nDigite o valor do raio (Questão 2): "))

resultado = classificar_cliente(newdot, dots_1, dots_2, raio_usuario)

print("Classificação com raio escolhido:", resultado)

# Gráfico Questão 2

for i in range(len(dots_1)):
    plt.plot(dots_1[i][0], dots_1[i][1], c='blue', marker='o')
    plt.plot(dots_2[i][0], dots_2[i][1], c='red', marker='o')

plt.plot(newdot[0], newdot[1], c='yellow', marker='s', markersize=12)

circle2 = plt.Circle((newdot[0], newdot[1]), raio_usuario, color='purple', fill=False)
plt.gca().add_patch(circle2)

plt.title("Questão 2 - Raio Escolhido pelo Usuário")
plt.legend(['Comédia','Drama','Novo Cliente'])
plt.show()

# QUESTÃO 3

ficcao = [((random.random() * 2.0) + 0.5, (random.random() * 2.0) + 1.0) for _ in range(25)]
acao = [((random.random() * 2.0)+1.0, (random.random()*2.0)+1.5) for _ in range(25)]
newdots = [((random.random()*2.0)+1.0, (random.random()*2.0)+1.5) for _ in range(3)]

def classificar_genero(ponto, ficcao, acao, r):

    contador_ficcao = 0
    contador_acao = 0

    for p in ficcao:
        if distancia(ponto, p) <= r:
            contador_ficcao += 1

    for p in acao:
        if distancia(ponto, p) <= r:
            contador_acao += 1

    if contador_ficcao > contador_acao:
        return "Ficção Científica"
    else:
        return "Ação"

raio_genero = float(input("\nDigite o valor do raio (Questão 3): "))

print("\n========== QUESTÃO 3 ==========")

for i, cliente in enumerate(newdots):
    resultado = classificar_genero(cliente, ficcao, acao, raio_genero)
    print(f"Cliente {i+1}: {resultado}")

# Gráfico Questão 3

for i in range(len(ficcao)):
    plt.plot(ficcao[i][0], ficcao[i][1], c='navy', marker='o')
    plt.plot(acao[i][0], acao[i][1], c='darkorange', marker='o')

for cliente in newdots:
    plt.plot(cliente[0], cliente[1], c='cyan', marker='s', markersize=10)

plt.title("Questão 3 - Ficção Científica vs Ação")
plt.legend(['Ficção Científica','Ação','Novos Clientes'])
plt.show()