# Questão 3) Elabore um programa que receberá o valor do peso e da altura do usuário e escreverá na tela o valor
# do seu Índice de Massa Corporal, o IMC, e a informação correspondente ao valor calculado. Para isso considere a
# equação:
# IMC = p / h**2 ,onde p é o peso e h é a altura. Considere também os seguintes parâmetros:
# • IMC < 20 → Abaixo do Normal;
# • 20 <= IMC < 25 → Normal;
# • 25 <= IMC < 30 → Sobrepeso;
# • 30 <= IMC < 35 → Obesidade leve;
# • 35 <= IMC < 40 → Obesidade moderada;
# • IMC >= 40 → Obesidade mórbida.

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