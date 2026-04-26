# Questão 13) Crie um programa que contenha uma função que calcule o fatorial de 10 valores inteiros digitados
# pelo usuário. Estes valores devem ser armazenados em uma lista e os resultados devem ser exibidos seguindo o
# exemplo:
# Resultados dos fatoriais:
# 2! = 2
# 3! = 6
# 4! = 24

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