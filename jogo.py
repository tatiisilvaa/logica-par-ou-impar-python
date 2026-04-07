# criando variaveis para o jogo
jogador1 = int(input('informe um numero:'))
jogador2 = int(input('informe um numero:'))

# operadores matematicos
# somar + ex: 1+1 = 2
# incrementar += ex: idade += 1
# subtracao - ex: 3-2 = 1
# decremento -= ex: idade -= 1
# multiplicacao *
# divisao / - ex: 3/2 = 1.5
# modulo % - 3%2 = 1 - traz o resto

numero = jogador1 + jogador2

# logica - if e else
if numero % 2 != 0:
    print('impar ganhou')
else:
    print('par ganhou')