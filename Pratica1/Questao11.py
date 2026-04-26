# Questão 11) Faça um programa que receba do usuário a medida do raio de uma esfera e calcule os seguintes
# parâmetros:
# • O comprimento: C = 2 ∗ π ∗ r ;
# • A área: A = π ∗ r 2;
# • E o volume: V = 3
# 4 π ∗ r 3;

import math

def calcular_parametros_esfera(raio):
    comprimento = 2 * math.pi * raio
    area = math.pi * raio**2
    volume = (4/3) * math.pi * raio**3
    return comprimento, area, volume

raio = float(input("Digite o valor do raio da esfera: "))
comprimento, area, volume = calcular_parametros_esfera(raio)
print(f"Comprimento: {comprimento}")
print(f"Área: {area}")
print(f"Volume: {volume}")