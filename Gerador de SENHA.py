import random

lower = 'abcdefghijklmnopqrstuvwxyz'
up = ('abcdefghijklmnopqrstuvwxyz').upper()
nume= ('0123456789')
num = nume + nume +nume +nume + nume +nume
carac = ('!@#$%&*?')
caracteris = carac + carac + carac + carac + carac
letras = lower + up
letrasNum = letras + num
letrasCa = letras + caracteris
carNum = caracteris + num
todos = lower + up + num + caracteris
tamanho = 10



while True:
    print()
    print('     M E N U     ')
    print('[1] - Gerar captcha de 10 caracteres')
    print('[2] - Gerar captcha personalizada com quantidade maxima de caracteres')
    print('[3] - Gerar captcha personalizada com quantidade maxima e tipo de caracteres ')
    print('[4] - Criar lista com 10 captchas  personalizada com quantidade maxima e tipo de caracteres  ')
    print('[0] - Para finalizar ')
    opcao = int(input('Digite uma opção: '))
    if opcao == 1:
        print()
        senha = "".join(random.sample(todos, tamanho))
        print(f'Captcha gerada = {senha}')
    elif opcao == 2:
        print()
        quant = int(input('Digite a quantidade de caracteres: '))
        senha2 = "".join(random.sample(todos, quant))
        print(f'Captcha gerada = {senha2}')
    elif opcao == 3:
        print()

        print()
        print('[1] - Para gerar uma captcha somente com letras (Maiusculas e minusculas )\n[2] - Para gerar uma captcha somente com numeros\n[3] - Para gerar uma captcha somente com caracteres especiais\n[4] - Para gerar uma captcha com letras e numeros\n[5] - Para gerar uma captcha com letras e caracteres especiais\n[6] - Para gerar uma captcha com numeros e caracteres especiais')
        opcao2 = int(input('Digite uma opção: '))
        quant2 = int(input('Digite a quantidade de caracteres: '))
        if opcao2 == 1:
            print()
            se3 = "".join(random.sample(letras, quant2))
            print(f'Captcha gerada = {se3}')

        elif opcao2 == 2:
            print()
            se4 = "".join(random.sample(num, quant2))
            print(f'Captcha gerada = {se4}')
        elif opcao2 == 3:
            print()
            se5 = "".join(random.sample(caracteris, quant2))
            print(f'Captcha gerada = {se5}')
        elif opcao2 == 4:
            print()
            se6 = "".join(random.sample(letrasNum, quant2))
            print(f'Captcha gerada = {se6}')
        elif opcao2 == 5:
            print()
            se7 = "".join(random.sample(letrasCa, quant2))
            print(f'Captcha gerada = {se7}')
        elif opcao2 == 6:
            print()
            se8 = "".join(random.sample(carNum, quant2))
            print(f'Captcha gerada = {se8}')


    elif opcao == 4:
        print('[1] - Para gerar as captcha somente com letras (Maiusculas e minusculas )\n[2] - Para gerar as captcha somente com numeros\n[3] - Para gerar as captcha somente com caracteres especiais\n[4] - Para gerar as captcha com letras e numeros\n[5] - Para gerar as captcha com letras e caracteres especiais\n[6] - Para gerar as captcha com numeros e caracteres especiais')
        escolha2 = int(input('Digite uma opção: '))
        quant2 = int(input('Digite a quantidade de caracteres: '))
        if escolha2 == 1:
            print()
            for i in range(10):
                senha31 = "".join(random.sample(letras, quant2))
                print(f'Captcha gerada {i}= {senha31}')
        elif escolha2 == 2:
            print()
            for i in range(10):
                senha41 = "".join(random.sample(num, quant2))
                print(f'Captcha gerada {i}= {senha41}')
        elif escolha2 == 3:
            print()
            for i in range(10):
                senha51 = "".join(random.sample(caracteris, quant2))
                print(f'Captcha gerada {i}= {senha51}')
        elif escolha2 == 4:
            print()
            for i in range(10):
                senha61 = "".join(random.sample(letrasNum, quant2))
                print(f'Captcha gerada {i}= {senha61}')
        elif escolha2 == 5:
            print()
            for i in range(10):
                x = "".join(random.sample(letrasCa, quant2))
                print(f'Captcha gerada {i}= {x}')
        elif escolha2 == 6:
            print()
            for i in senha81(10):
                senha81 = "".join(random.sample(carNum, quant2))
                print(f'Captcha gerada {i}= {senha81}')
    elif opcao == 0:
        break
    else:
        print('Opção invalida, tente novamente')