from time import sleep

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=>"""

saldo = 0
limite = 500
extrato = ''
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    opcao = input(menu)

    if opcao == 'd':
        print('-'*20)
        print('Depósito')
        print('-'*20)

        valor = float(input('Valor do Depósito: R$ '))

        if valor > 0:
            saldo += valor
            extrato += f'- Depositado: R$ {valor:.2f}.\n'
            print('Depósito concluído com sucesso!')
            sleep(1)
        else:
            print('Operação inválida: Valor incorreto, tente novamente!')
            sleep(1.5)
    elif opcao == 's':
        print('-'*20)
        print('Saque')
        print('-'*20)

        if numero_saques < 3:
            valor = float(input('Valor do Saque: R$ '))

            if valor > saldo:
                print('Operação inválida: Valor maior do que o disponivel!')
                sleep(1.5)
            else:
                if valor > 0 and valor <= 500:
                    saldo -= valor
                    extrato += f'- Sacado: R$ {valor:.2f}.\n'
                    numero_saques += 1
                    print('Saque concluído com sucesso!')
                    sleep(1)
                else:
                    print('Operação inválida: Valor incorreto, tente novamente!')
                    sleep(1.5)
        else:
            print('Operação inválida: Limite de Saques diário atingido.')
            sleep(1.5)
    elif opcao == 'e':
        print('-'*20)
        print('Extrato')
        print('-'*20)

        print(extrato)
        print(f'Saldo: {saldo:.2f}')
    elif opcao == 'q':
        break
    else:
        print('Operação inválida, por favor selecione novamente a opção desejada.')
        sleep(2)
