# Questão 1) Faça um programa que leia uma quantidade indeterminada de números positivos e conte quantos deles
# estão nos seguintes intervalos: [0-25], [26-50], [51-75] e [76-100]. A entrada de dados deverá terminar quando for
# lido um número negativo.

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