# Questão 7) Elabore um programa que faça a conversão de um valor de temperatura digitado pelo usuário na escala
# Celsius para a escala Kelvin ou Fahrenheit. O programa deve conter uma função realizar o cálculo e retornar o valor
# calculado. Considere utilizar estrutra condicional para definir em qual escala a temperatura ser calculada a partir
# da escolha do usuário. Considere também as seguintes equações:
# • K = C + 273;
# • F = 1.8C + 32.

def calcular_temperatura(valor_celsius, escala):
    if escala == "K":
        return valor_celsius + 273
    elif escala == "F":
        return 1.8 * valor_celsius + 32
    else:
        return None
    

valor_celsius = float(input("Digite a temperatura em Celsius: "))
escala = input("Digite a escala para conversão (K para Kelvin, F para Fahrenheit): ").upper()

resultado = calcular_temperatura(valor_celsius, escala)
if resultado is not None:
    print(f"A temperatura convertida é: {resultado} {escala}")
else:
    print("Escala inválida.")