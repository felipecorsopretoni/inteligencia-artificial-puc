# Questão 5) Faça um programa que, dado um conjunto de 10 números armazenados em uma lista, determine o
# menor valor, o maior valor e a soma dos valores.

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
