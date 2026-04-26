# Questão 6) Crie um programa que contenha uma função para descobrir o valor de uma parcela em atraso a ser
# paga em uma compra. A função deve receber o valor da parcela e o número de dias em atraso para calcular o novo
# valor, sabendo que o juros por dia de atraso é 10%.

def calcular_parcela_atrasada(valor_parcela, numero_dias_atraso):
    juros_por_dia = 0.10

    for i in range(numero_dias_atraso):
         valor_parcela += valor_parcela * juros_por_dia
    return valor_parcela

valor_parcela = float(input("Digite o valor da parcela: "))
numero_dias_atraso = int(input("Digite o número de dias em atraso: "))

novo_valor = calcular_parcela_atrasada(valor_parcela, numero_dias_atraso)
print(f"O valor da parcela em atraso é: {novo_valor}")