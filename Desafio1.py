
tela = """
        *****  MENU BANCO CLIENTE XXX - Seja bem vindo! *****
          s - Saque
          d - Deposito
          e - Extrato
          x - Sair

          Selecione uma das opções acima:
          ***************************************************         
          """

import time

extrato_saques = []
extrato_depositos = []

saldo = 0.00
saques_realizados = 0
depositos_realizados = 0

acumulado_depositos = 0
acumulado_saques = 0

while True:
    montante=0

    menu = input(tela)

    if menu == 'd':    #Deposito
        print("\nOpção Deposito Selecionada. O seu saldo atual é de R$: %.2f" %saldo)
        montante=float(input("\nFavor inserir o valor a ser depositado: "))
        if montante < 0:
            print("\nOperação NÃO realizada. Não é possível o depósito de valores negativos!")
        else:
            saldo = saldo + montante
            print ("\nOperação realizada. O seu saldo atualizado é de R$: %.2f" %saldo)
            extrato_depositos.insert(depositos_realizados,montante)
            acumulado_depositos = acumulado_depositos + montante
            depositos_realizados +=1
            
    elif menu == 's':    #Saque
        if saques_realizados >= 3:
            print ("\nNÃO é possível realizar a operação! Seu limite diário de saques foi atingido")
        else:
            if saldo == 0:
                print("\nNÃO é possível realizar a operação! O seu saldo é insuficiente: R$: %.2f" %saldo)
            else:
                print("\nOpção Saque Selecionada. Quantidade de saques possíveis no dia de hoje: "f"{3-saques_realizados}")
                montante=float(input("\nO seu saldo atual é de R$ "f"{saldo}. Qual o valor você deseja sacar? "))
                
                if montante > saldo:
                    print("\nNÃO é possível realizar a operação! O valor solicitado é maior do que o saldo R$: %.2f" %saldo)
                elif (montante > 500) or (montante < 0.01):
                    print("\nNÃO é possível realizar a operação! Selecione um valor entre R$ 0.01 e R$ 500.00!")
                else:
                    saldo = saldo - montante
                    print ("\nOperação realizada com sucesso! O seu saldo atualizado é de R$: %.2f" %saldo)
                    extrato_saques.insert(saques_realizados,montante*-1)
                    acumulado_saques = acumulado_saques + montante
                    saques_realizados +=1
                    
    elif menu == 'e':    #Extrato
        print("Opção Extrato \n")
        
        print("\nHistórico registrado na Operação Depósito R$: %.2f" %acumulado_depositos)
        print(extrato_depositos)

        print("\nHistórico registrado na Operação Saque R$: %.2f" %acumulado_saques)
        print(extrato_saques)

        print("\nO saldo atualizado da conta é de R$: %.2f" %saldo)

    elif menu == 'x':    #Sair
        print("\nAplicação encerrada. Agradecemos por usar os nossos serviços! \n")
        print(menu)
        break

    else:
        print("\nOpção Invalida! Selecione uma opção válida. \n")

    time.sleep(2)