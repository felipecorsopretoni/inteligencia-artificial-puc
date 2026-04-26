print("\n================ QUESTÃO 1 ================\n")
# Questão 1) Faça um programa que leia uma quantidade indeterminada...
count_0_25 = 0
count_26_50 = 0
count_51_75 = 0
count_76_100 = 0

while True:
    num = int(input("Digite um número positivo (negativo para sair): "))
    if num < 0:
        break
    elif 0 <= num <= 25:
        count_0_25 += 1
    elif 26 <= num <= 50:
        count_26_50 += 1
    elif 51 <= num <= 75:
        count_51_75 += 1
    elif 76 <= num <= 100:
        count_76_100 += 1
        
print("Intervalo [0-25]:", count_0_25)
print("Intervalo [26-50]:", count_26_50)
print("Intervalo [51-75]:", count_51_75)
print("Intervalo [76-100]:", count_76_100)

# Resultado:
# Digite um número positivo (negativo para sair): 10
# Digite um número positivo (negativo para sair): 10
# Digite um número positivo (negativo para sair): 6
# Digite um número positivo (negativo para sair): 7
# Digite um número positivo (negativo para sair): -1
# Intervalo [0-25]: 4
# Intervalo [26-50]: 0
# Intervalo [51-75]: 0
# Intervalo [76-100]: 0


print("\n================ QUESTÃO 2 ================\n")
# Questão 2
populacao_a = 1000000
populacao_b = 500000
anos = 0

while populacao_b <= populacao_a:
    populacao_a += populacao_a * 0.05
    populacao_b += populacao_b * 0.20
    anos += 1

print("População do país A:", int(populacao_a))
print("População do país B:", int(populacao_b))
print("Número de anos necessários:", anos)

# Resultado:
# População do país A: 1340095
# População do país B: 1492992
# Número de anos necessários: 6


print("\n================ QUESTÃO 3 ================\n")
# Questão 3
peso = float(input("Digite o seu peso (kg): "))
altura = float(input("Digite a sua altura (m): "))
imc = peso / altura**2

if imc < 20:
    print("Abaixo do Normal")
elif 20 <= imc < 25:
    print("Normal")
elif 25 <= imc < 30:
    print("Sobrepeso")
elif 30 <= imc < 35:
    print("Obesidade leve")
elif 35 <= imc < 40:
    print("Obesidade moderada")
else:
    print("Obesidade mórbida")

# Resultado:
# Digite o seu peso (kg): 67
# Digite a sua altura (m): 1.73
# Normal


print("\n================ QUESTÃO 4 ================\n")
# Questão 4
numero = int(input("Digite um número entre 1 e 10 para ver a tabuada: "))
if 1 <= numero <= 10:
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
else:
    print("Número inválido. Digite um número entre 1 e 10.")

# Resultado:
# Digite um número entre 1 e 10 para ver a tabuada: 10
# 10 x 1 = 10
# 10 x 2 = 20
# 10 x 3 = 30
# 10 x 4 = 40
# 10 x 5 = 50
# 10 x 6 = 60
# 10 x 7 = 70
# 10 x 8 = 80
# 10 x 9 = 90
# 10 x 10 = 100


print("\n================ QUESTÃO 5 ================\n")
# Questão 5
lista = []
for i in range(10):
    numero = float(input("digite um numero: "))
    lista.append(numero)

menor = min(lista)
maior = max(lista)
soma = sum(lista)

print(f"Menor valor: {menor}")
print(f"Maior valor: {maior}")
print(f"Soma dos valores: {soma}")

# Resultado:
# digite um numero: 5
# digite um numero: 2
# digite um numero: 10
# digite um numero: 1
# digite um numero: 11
# digite um numero: 19
# digite um numero: 20
# digite um numero: 22
# digite um numero: 56
# digite um numero: 9
# Menor valor: 1.0
# Maior valor: 56.0
# Soma dos valores: 155.0


print("\n================ QUESTÃO 6 ================\n")
# Questão 6
def calcular_parcela_atrasada(valor_parcela, numero_dias_atraso):
    juros_por_dia = 0.10
    for i in range(numero_dias_atraso):
         valor_parcela += valor_parcela * juros_por_dia
    return valor_parcela

valor_parcela = float(input("Digite o valor da parcela: "))
numero_dias_atraso = int(input("Digite o número de dias em atraso: "))
novo_valor = calcular_parcela_atrasada(valor_parcela, numero_dias_atraso)
print(f"O valor da parcela em atraso é: {novo_valor}")

# Resultado:
# Digite o valor da parcela: 100
# Digite o número de dias em atraso: 12
# O valor da parcela em atraso é: 313.84283767209996


print("\n================ QUESTÃO 7 ================\n")
# Questão 7
def calcular_temperatura(valor_celsius, escala):
    if escala == "K":
        return valor_celsius + 273
    elif escala == "F":
        return 1.8 * valor_celsius + 32
    else:
        return None
    
valor_celsius = float(input("Digite a temperatura em Celsius: "))
escala = input("Digite a escala (K ou F): ").upper()
resultado = calcular_temperatura(valor_celsius, escala)

if resultado is not None:
    print(f"A temperatura convertida é: {resultado} {escala}")
else:
    print("Escala inválida.")

# Resultado:
# Digite a temperatura em Celsius: 10
# Digite a escala (K ou F): k
# A temperatura convertida é: 283.0 K


print("\n================ QUESTÃO 8 ================\n")
# Questão 8
lista_notas = []
while True:
    nota = float(input("Digite uma nota (-1 para encerrar): "))
    if nota == -1:
        break
    lista_notas.append(nota)

print(f"Quantidade de valores lidos: {len(lista_notas)}")
print("Valores:", lista_notas)
print("Valores inversos:")
for nota in reversed(lista_notas):
    print(nota)

soma = sum(lista_notas)
media = soma / len(lista_notas) if lista_notas else 0
print("Soma:", soma)
print("Média:", media)

acima_media = 0
for nota in range(len(lista_notas)):
    if lista_notas[nota] > media:
        acima_media += 1
print("Acima média:", acima_media)

abaixo_sete = 0
for nota in range(len(lista_notas)):
    if lista_notas[nota] < 7:
        abaixo_sete += 1
print("Abaixo de 7:", abaixo_sete)
print("Programa Finalizado!")

# Resultado:
# Digite uma nota (-1 para encerrar): 10
# Digite uma nota (-1 para encerrar): 9
# Digite uma nota (-1 para encerrar): 8
# Digite uma nota (-1 para encerrar): -1
# Quantidade de valores lidos: 3
# Valores: [10.0, 9.0, 8.0]
# Valores inversos:
# 8.0
# 9.0
# 10.0
# Soma: 27.0
# Média: 9.0
# Acima média: 1
# Abaixo de 7: 0
# Programa Finalizado!

print("\n================ QUESTÃO 9 ================\n")
# Questão 9
lista = []
for i in range(10):
    numero = float(input(f"Digite o {i+1}º número: "))
    lista.append(numero)

def transformar_lista(lista):
    for i in range(len(lista)):
        if i % 2 == 0:
            lista[i] *= 3
        else:
            lista[i] **= 2
    return lista

def ordenar_lista(lista):
    return sorted(lista, key=lambda x: (x % 2 == 0, x), reverse=True)

lista = transformar_lista(lista)
lista = ordenar_lista(lista)
print("Lista transformada e ordenada:", lista)

# Resultado:
# Digite o 1º número: 10
# Digite o 2º número: 1
# Digite o 3º número: 12
# Digite o 4º número: 3
# Digite o 5º número: 4
# Digite o 6º número: 5
# Digite o 7º número: 64
# Digite o 8º número: 22
# Digite o 9º número: 12
# Digite o 10º número: 23
# Lista transformada e ordenada: [484.0, 192.0, 36.0, 36.0, 30.0, 12.0, 529.0, 25.0, 9.0, 1.0]


print("\n================ QUESTÃO 10 ================\n")
# Questão 10
import math
def calcular_raizes(a, b, c):
    if a == 0:
        print("A equação não é do segundo grau.")
        return
    delta = b**2 - 4*a*c
    if delta < 0:
        print("A equação não possui raízes reais.")
    elif delta == 0:
        raiz = -b / (2*a)
        print(f"A equação possui uma raiz real: {raiz}")
    else:
        raiz1 = (-b + math.sqrt(delta)) / (2*a)
        raiz2 = (-b - math.sqrt(delta)) / (2*a)
        print(f"A equação possui duas raízes reais: {raiz1} e {raiz2}")

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))
calcular_raizes(a, b, c)

# Resultado:
# Digite o valor de a: 10
# Digite o valor de b: 20
# Digite o valor de c: 30
# A equação não possui raízes reais.


print("\n================ QUESTÃO 11 ================\n")
# Questão 11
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

# Resultado:
# Digite o valor do raio da esfera: 10
# Comprimento: 62.83185307179586
# Área: 314.1592653589793
# Volume: 4188.790204786391


print("\n================ QUESTÃO 12 ================\n")
# Questão 12
opinioes = {"O": 0, "B": 0, "R": 0, "U": 0}
total_votos = 0

while True:
    opiniao = input("Digite sua opinião (O, B, R, U) ou 'S' para sair: ").upper()
    if opiniao == "S":
        break
    if opiniao in opinioes:
        opinioes[opiniao] += 1
        total_votos += 1
    else:
        print("Opção inválida.")

if total_votos > 0:
    for chave, valor in opinioes.items():
        porcentagem = (valor / total_votos) * 100
        print(f"{chave}: {porcentagem:.2f}%")
else:
    print("Nenhum voto registrado.")

# Resultado:
# Digite sua opinião (O, B, R, U) ou 'S' para sair: o
# Digite sua opinião (O, B, R, U) ou 'S' para sair: b
# Digite sua opinião (O, B, R, U) ou 'S' para sair: b
# Digite sua opinião (O, B, R, U) ou 'S' para sair: b
# Digite sua opinião (O, B, R, U) ou 'S' para sair: b
# Digite sua opinião (O, B, R, U) ou 'S' para sair: r
# Digite sua opinião (O, B, R, U) ou 'S' para sair: r
# Digite sua opinião (O, B, R, U) ou 'S' para sair: r
# Digite sua opinião (O, B, R, U) ou 'S' para sair: u 
# Digite sua opinião (O, B, R, U) ou 'S' para sair: u
# Digite sua opinião (O, B, R, U) ou 'S' para sair: s
# O: 10.00%
# B: 40.00%
# R: 30.00%
# U: 20.00%

print("\n================ QUESTÃO 13 ================\n")
# Questão 13
lista = []
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)

for i in range(10):
    valor = int(input(f"Digite o {i+1}º valor inteiro: "))
    lista.append(valor)

print("Resultados dos fatoriais:")
for valor in lista:
    print(f"{valor}! = {fatorial(valor)}")

# Resultado:
# Digite o 1º valor inteiro: 10
# Digite o 2º valor inteiro: 1
# Digite o 3º valor inteiro: 12
# Digite o 4º valor inteiro: 1
# Digite o 5º valor inteiro: 12
# Digite o 6º valor inteiro: 1
# Digite o 7º valor inteiro: 12
# Digite o 8º valor inteiro: 33
# Digite o 9º valor inteiro: 21
# Digite o 10º valor inteiro: 11

# Resultados dos fatoriais:
# 10! = 3628800
# 1! = 1
# 12! = 479001600
# 1! = 1
# 12! = 479001600
# 1! = 1
# 12! = 479001600
# 33! = 8683317618811886495518194401280000000
# 21! = 51090942171709440000
# 11! = 39916800

print("\n================ QUESTÃO 14 ================\n")
# Questão 14
def Estatisticas(lista):
    n = len(lista)
    media = sum(lista) / n
    lista_ordenada = sorted(lista)
    if n % 2 == 0:
        mediana = (lista_ordenada[n//2 - 1] + lista_ordenada[n//2]) / 2
    else:
        mediana = lista_ordenada[n//2]
    variancia = sum((x - media) ** 2 for x in lista) / n
    desvio_padrao = variancia ** 0.5
    maior_valor = max(lista)
    menor_valor = min(lista)
    return media, mediana, variancia, desvio_padrao, maior_valor, menor_valor

numeros = []
while True:
    numero = float(input("Digite um número (ou -1 para encerrar): "))
    if numero == -1:
        break
    numeros.append(numero)

if numeros:
    media, mediana, variancia, desvio_padrao, maior_valor, menor_valor = Estatisticas(numeros)
    print(f"Média: {media}")
    print(f"Mediana: {mediana}")
    print(f"Variância: {variancia}")
    print(f"Desvio Padrão: {desvio_padrao}")
    print(f"Maior valor: {maior_valor}")
    print(f"Menor valor: {menor_valor}")
else:
    print("Nenhum número foi digitado.")

# Resultado:
# Digite um número (ou -1 para encerrar): 10
# Digite um número (ou -1 para encerrar): 12
# Digite um número (ou -1 para encerrar): 122
# Digite um número (ou -1 para encerrar): 32
# Digite um número (ou -1 para encerrar): 12
# Digite um número (ou -1 para encerrar): 12
# Digite um número (ou -1 para encerrar): 122
# Digite um número (ou -1 para encerrar): -1
# Média: 46.0
# Mediana: 12.0
# Variância: 2358.8571428571427
# Desvio Padrão: 48.5680671105732
# Maior valor: 122.0
# Menor valor: 10.0
