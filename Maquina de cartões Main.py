conta = {"ana": "123" }

Taxas = {"pix": 10, "credito_2x": 20, "credito_3x": 25, "boleto": 10}

sim = 1
nao = 2
loguin = False

def calcular_p (valor_produto,v_p):
    v_decimal = valor_produto / 100
    acrecimo = v_p * v_decimal
    return acrecimo

def desconto ():
    desconto = calcular_p(valor_produto,)
    valor_total = desconto - valor_produto

while loguin == False:
    print(f"\nbem-vindo!\n\nja possui um usuario?\n\nSe sim, digite [{sim}]!\nse não, digite [{nao}]!\n")

    entrada1 = int(input("possui usuario?: "))

    if entrada1 == 1:

        usuario = str(input("\ndigite seu nome de usuario: "))

        if usuario in conta:

            senha = input("\ndigite sua senha: ")

            if conta[usuario] == senha:
                loguin = True
                print("\n\nloguin realizado com sucesso, bem-vindo")

                while loguin == True:

                    print(f"\ndeseja iniciar uma compra?\n Se sim, digite {sim} \n se não, digite {nao}!")
    
                    iniciar_compra = int(input("deseja iniciar uma compra?: "))

                    if iniciar_compra == sim:
                        valor_produto = float(input("\nqual o valor do produto?: "))
                        pix = 1
                        credito_2x = 2
                        credito_3x = 3
                        boleto = 4
                        vendedor = 5

                        print(f"\nformas de pagamento - valores de acrescimo\n\n [{pix}] pix = 10%\n [{credito_2x}] Cartão de credito(2x) = 20%\n [{credito_3x}] cartão de credito(3x) = 25%\n [{boleto}] boleto bancario = 10%" )
                        forma_Pagamento = int(input("\nescolha sua forma de pagamento: "))

                        if forma_Pagamento == pix:
                            acrecimo = calcular_p(valor_produto,10 )
                            valor_total = acrecimo + valor_produto
                            print(f"\no valor total da sua compra é: {valor_total}")

                        elif forma_Pagamento == credito_2x:
                            acrecimo = calcular_p(valor_produto,20 )
                            valor_total = acrecimo + valor_produto
                            print(f"\no valor total da sua compra é: {valor_total}")

                        elif forma_Pagamento == credito_3x:
                            acrecimo = calcular_p(valor_produto,25 )
                            valor_total = acrecimo + valor_produto
                            print(f"\no valor total da sua compra é: {valor_total}")

                        elif forma_Pagamento == boleto:
                            acrecimo = calcular_p(valor_produto,10 )
                        valor_total = acrecimo + valor_produto
                        print(f"\no valor total da sua compra é: {valor_total}")

                    elif iniciar_compra == 2:

                        print(f"Deseja sair?\n\n Se sim, digite {sim}! \n se não, digite {nao}!")

                        Sair = int(input("Deseja sair?: "))

                        if Sair == 1:
                            loguin = False
                        elif Sair == 2:
                            print("Obrigado, ate mais tarde!")
                    else:
                        print("opção invalida ! \n\n escolha uma das opções listadas")
                    

            elif conta[usuario] != senha:
                print("senha incorreta, tente novamente!")

        else:
            print("usuario não encontrado!")    

    elif entrada1 == 2:
        print(f"\ndeseja criar um usuario?\n\nSe sim, digite [{sim}]!\nSe não, digite [{nao}]!")
        entrada2 = int(input("\nCriar usuario?: "))

        if entrada2 == 1:
            usuario = str(input("\nEscolha um nome de usuario: "))
            senha = input("Escolha uma senha: ")

            conta[usuario] = senha

            pagamento_pix = "pix"
            taxa_pix = int(input("Qual o acrescimo (em porcentagem) que será cobrado no pix?: "))

            pagamento_credito2x = "credito_2x"
            taxa_credito2x = int(input("Qual o acrescimo (em porcentagem) que será cobrado em 3x no credito?: "))

            pagamento_credito3x = "credito_3x"
            taxa_credito3x = int(input("Qual o acrescimo (em porcentagem) que será cobrado em 3x no credito?: "))

            pagamento_boleto = "boleto"
            taxa_boleto = input(input("Qual o acrescimo (em porcentagem) que será cobrado no Boleto?: "))

            Taxas[pagamento_pix] = taxa_pix
            Taxas[pagamento_credito2x] = taxa_credito2x
            Taxas[pagamento_credito3x] = taxa_credito3x
            Taxas[pagamento_boleto] = taxa_boleto

            print("\nNovo usuario adicionado com sucesso!\n\nRetorne ao menu inicial.")

        elif entrada2 == nao:
            print("Obrigado, ate mais tarde!")
    else:
        print("opção invalida! Escolha uma das opções acima!")


    
    





