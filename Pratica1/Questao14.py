# Questão 14) Faça um programa que receba uma quantidade indefinida de números digitados pelo usuário e
# armazene-os em uma lista. Quando o usuário quiser encerrar o programa, ele deve digitar −1 e este valor não
# deve ser inserido na lista. Estes números podem ser inteiros ou floats, sem restrição. Crie uma função chamada
# Estatisticas que deve retornar para o usuário os seguintes valores calculados dos valores contidos na lista dig-
# itada pelo usuário:
# • Nédia;
# • Mediana;
# • Variância;
# • Desvio Padrão;
# • Maior valor;
# • Menor Valor.
# Para tal fim, considere as propostas abaixo:
# a) Crie o código da função elaborando a lógica necessária para extrair os valores pedidos no enunciado.
# b) Utilize os recursos da biblioteca Numpy para realizar os cálculos necessários.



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