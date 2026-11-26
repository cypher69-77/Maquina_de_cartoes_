conta = {"alana": "123" }
Historico_de_compras = [130.00, 140.00, 150.00]
Taxas = {"pix": 10, "credito_2x": 20, "credito_3x": 25, "boleto": 10}
produtos = {"cafe": 2.50, "suco": 5.00}
comanda = {}


sim = 1
nao = 2
loguin = False
menu_inicial = False

def calcular_p (valor_produto,v_p):
    v_decimal = valor_produto / 100
    acrecimo = v_p * v_decimal
    return acrecimo

def desconto ():
    desconto = calcular_p(valor_produto,valor_total)
    valor_total = desconto - valor_produto

while loguin == False:
    print(f"\nbem-vindo!\n\nja possui um usuario?\n\nSe sim, digite [{sim}]!\nse não, digite [{nao}]!\n")

    entrada1 = int(input("possui usuario?: "))

    if entrada1 == 1:

        usuario = str(input("digite seu nome de usuario: "))

        if usuario in conta:

            senha = input("digite sua senha: ")

            if conta[usuario] == senha:
                loguin = True
                print("\nloguin realizado com sucesso, bem-vindo")

                while loguin == True:

                    menu_inicial = True
                    while menu_inicial == True:
                        print("\n\n============ Menu Inicial ============\n\n------------iniciar compra------------\n---------Historico de compras---------\n---------------Produtos---------------\n----------Cadastrar produtos----------\n-----------------Sair-----------------\n\n==== Escolha uma das opções acima! ===\n")
                        Funções = str(input(": "))  

                        if Funções == "iniciar compra":

                            iniciar_compra = int(input(f"\n\ndeseja iniciar uma compra?\n\nSe sim, digite {sim} \nse não, digite {nao}!\n: "))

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

                                    finalizar_compra = int(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [{sim}]!\nse não, digite [{nao}]!\n"))

                                    if finalizar_compra == sim:
                                        Historico_de_compras.append (valor_total)
                            

                                elif forma_Pagamento == credito_2x:
                                    acrecimo = calcular_p(valor_produto,20 )
                                    valor_total = acrecimo + valor_produto
                                    print(f"\no valor total da sua compra é: {valor_total}")
                                    finalizar_compra = int(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite[{sim}]!\nSe não, digite[{nao}]!\n"))

                                    if finalizar_compra == sim:
                                        Historico_de_compras.append (valor_total)

                                elif forma_Pagamento == credito_3x:
                                    acrecimo = calcular_p(valor_produto,25 )
                                    valor_total = acrecimo + valor_produto
                                    print(f"\no valor total da sua compra é: {valor_total}")
                                    finalizar_compra = int(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [{sim}]!\nse não, digite [{nao}]!\n"))

                                    if finalizar_compra == sim:
                                        Historico_de_compras.append (valor_total)

                                elif forma_Pagamento == boleto:
                                    acrecimo = calcular_p(valor_produto,10 )
                                    valor_total = acrecimo + valor_produto
                                    print(f"\no valor total da sua compra é: {valor_total}")
                                    finalizar_compra = int(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [{sim}]!\nse não, digite [{nao}]!\n"))
                                                                
                                    if finalizar_compra == sim:
                                       Historico_de_compras.append (valor_total)
        
                                else:
                                    print("opção invalida, escolha uma das opções acima!")
                            elif iniciar_compra == 2:
                                break

                        elif Funções == "Historico de compras":
                            print(Historico_de_compras)
                            retornar_ao_menu = int(input("deseja retornar ao menu inicial?\n\nse sim digite [{sim}]!\nse não, digite [{nao}]!\n"))

                            if retornar_ao_menu == sim:
                                break

#Incompleto
                        elif Funções == "Produtos":
                            print(produtos)

                        elif Funções == "Cadastrar produtos":
                            print("funcionou4")

                        elif Funções == "Sair":
                            deslogar = str(input("deseja desfazer o loguin?: "))

                            if deslogar == "sim":
                                loguin = False
                                menu_inicial = False
                            elif deslogar == "nao":
                                print("Obrigado, ate mais tarde!")
                                break
                        else:
                            print("opção invalida, escolha uma das opções disponiveis!")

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

            print("\nNovo usuario adicionado com sucesso!\n\nRetorne ao menu inicial.")

        elif entrada2 == nao:
            print("Obrigado, ate mais tarde!")
    else:
        print("opção invalida! Escolha uma das opções acima!")
