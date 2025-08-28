import random

opcoes = ["pedra", "papel", "tesoura"]

vitorias = 0
derrotas = 0
empates = 0

print("=== Bem-vindo ao jogo Pedra, Papel, Tesoura ===")

while True:
    jogador = input(
        "Escolha pedra, papel ou tesoura (ou 'sair' para encerrar): ").lower()

    if jogador == "sair":
        print("\n=== Placar final ===")
        print(f"Vitórias: {vitorias}")
        print(f"Derrotas: {derrotas}")
        print(f"Empates: {empates}")
        print("Obrigado por jogar! Até a próxima.")
        break

    if jogador not in opcoes:
        print("Opção inválida! Tente novamente.")
        continue

    computador = random.choice(opcoes)
    print(f"O computador escolheu: {computador}")

    if jogador == computador:
        print("Empate!")
        empates += 1
    elif (
        (jogador == "pedra" and computador == "tesoura") or
        (jogador == "papel" and computador == "pedra") or
        (jogador == "tesoura" and computador == "papel")
    ):
        print("Você ganhou!")
        vitorias += 1
    else:
        print("Você perdeu!")
        derrotas += 1
