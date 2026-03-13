import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print('Bem-vindo ao jogo de adivinhação!')
print('Tente adivinhar o número entre 1 e 100.')

while True:
    print('-' * 30)

    try:
        palpite = int(input('Digite seu palpite: '))
    except ValueError:
        print('Entrada inválida. Digite apenas números inteiros.')
        continue

    if palpite < 1 or palpite > 100:
        print('Número inválido. Digite um valor entre 1 e 100.')
        continue

    tentativas += 1

    if palpite > numero_secreto:
        print('Muito alto!')
    elif palpite < numero_secreto:
        print('Muito baixo!')
    else:
        print(f'Parabéns! Você acertou o número em {tentativas} tentativas.')
        break