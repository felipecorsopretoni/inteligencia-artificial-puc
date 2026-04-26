# Questão 2) Dois países A e B possuem população igual a 1.000.000 e 500.000 pessoas, respectivamente. A Taxa de
# crescimento populacional destes dois países é de 5% e 20%, respectivamente. Elabore um programa que escreva
# na tela a população dos dois países até que a população do país B seja maior do que a do país A e o número de anos
# necessários para isso aconteça.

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