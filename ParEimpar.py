import random
vitorias = 0
resultado = ''
print(' vamos jogar par ou impar!')
while True:
    pc = random.randint(0, 10)
    usuario = 0
    par_impar = ''
    usuario = int(input('Digite um valor: '))
    while True:
        par_impar = input('Par ou Impar? [P/I]').upper().strip()
        if par_impar == 'P' or par_impar == 'I':
            break
        else:
            print('digite uma opção valida!')
            continue
    soma = pc + usuario
    if soma % 2 == 0:
        resultado = 'PAR'
    else:
        resultado = 'IMPAR'
    print(f'voce jogou {usuario} e o computador {pc}. Total de {soma} DEU {resultado} ')
    if par_impar == 'I' and resultado == 'IMPAR':
        print('voce ganhou!')
        vitorias += 1
    elif par_impar == 'P' and resultado == 'PAR':
        print('voce ganhou!')
        vitorias += 1
    else:
        print('voce perdeu!')
        break
print(f'GAME OVER! Voce ganhou {vitorias} vezes.')
