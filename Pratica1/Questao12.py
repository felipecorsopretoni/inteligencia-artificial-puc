# Questão 12) Considere uma pesquisa sendo feita para coletar informações sobre a 
# opinião da população em relação a uma marca de refrigerante. 
# Os usuários podem dar a opinião digitando as seguintes letras, O para ótimo, B
# para bom, R para regular e U para ruim. Crie o programa que receba a opção do usuário e, que ao final da pesquisa,
# escreva na tela a porcentagem de pessoas que votou em cada uma das opções de avaliação.

opinioes = {"O": 0, "B": 0, "R": 0, "U": 0}

total_votos = 0

while True:
    opiniao = input("Digite sua opinião (O, B, R, U) ou 'S' para sair: ").upper()
    if opiniao == "S":
        break
    if opiniao in opinioes:
        opinioes[opiniao] += 1
        total_votos += 1
    else:
        print("Opção inválida. Tente novamente.")

if total_votos > 0:
    for chave, valor in opinioes.items():
        porcentagem = (valor / total_votos) * 100
        print(f"{chave}: {porcentagem:.2f}%")
else:
    print("Nenhum voto registrado.")