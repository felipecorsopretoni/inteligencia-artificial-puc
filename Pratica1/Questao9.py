# Questão 9) Faça um Programa que receba uma lista de 10 números float digitados pelo usuário. Este programa
# deve conter funções que executem transformações na lista conforme as instruções abaixo:
# • Os elementos de índice par (incluindo o índice zero) devem ser multiplicados por 3.
# • Os elementos de índice ímpar devem ser elevados ao quadrado.
# • Por fim, suponha que a lista resultante das operações acima tenha a seguinte configuração: [22, 7, 10, 25, 52, 12, 33, 36, 50, 105].
# Crie uma função ordene os elementos da lista que você obteve, conforme o exemplo: [52, 25, 10, 7, 22, 105, 50, 36, 33, 12].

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