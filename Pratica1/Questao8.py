# Questão 8) Faça um programa que leia um número indeterminado de valores, correspondentes a notas, encer-
# rando a entrada de dados quando for informado um valor igual a -1 (que não deve ser armazenado). Após esta
# entrada de dados, faça:
# a) Mostre a quantidade de valores que foram lidos;
# b) Exiba todos os valores na ordem em que foram informados, um ao lado do outro;
# c) Exiba todos os valores na ordem inversa à que foram informados, um abaixo do outro;
# d) Calcule e mostre a soma dos valores;
# e) Calcule e mostre a média dos valores;
# f) Calcule e mostre a quantidade de valores acima da média calculada;
# g) Calcule e mostre a quantidade de valores abaixo de sete;
# h) Encerre o programa com a mensagem: "Programa Finalizado!".

lista_notas = []

while True:
    nota = float(input("Digite uma nota (-1 para encerrar): "))
    if nota == -1:
        break
    lista_notas.append(nota)

# a) Mostre a quantidade de valores que foram lidos
print(f"Quantidade de valores lidos: {len(lista_notas)}")

# b) Exiba todos os valores na ordem em que foram informados, um ao lado do outro
print("Valores na ordem informada:", end=" ")
for nota in lista_notas:
    print(nota, end=" ")
print()

# c) Exiba todos os valores na ordem inversa à que foram informados, um abaixo do outro
print("Valores na ordem inversa:")
for nota in reversed(lista_notas):
    print(nota)

# d) Calcule e mostre a soma dos valores
soma = sum(lista_notas)
print(f"Soma dos valores: {soma}")

# e) Calcule e mostre a média dos valores
media = soma / len(lista_notas) if lista_notas else 0
print(f"Média dos valores: {media}")

# f) Calcule e mostre a quantidade de valores acima da média calculada
acima_media = 0
for nota in range(len(lista_notas)):
    if lista_notas[nota] > media:
        acima_media += 1
print(f"Quantidade de valores acima da média: {acima_media}")

# g) Calcule e mostre a quantidade de valores abaixo de sete
abaixo_sete = 0
for nota in range(len(lista_notas)):
    if lista_notas[nota] < 7:
        abaixo_sete += 1
print(f"Quantidade de valores abaixo de sete: {abaixo_sete}")

# h) Encerre o programa com a mensagem: "Programa Finalizado!"
print("Programa Finalizado!")