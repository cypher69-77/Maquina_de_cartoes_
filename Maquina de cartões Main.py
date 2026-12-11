conta = {"alana": "123" }
emojicafe = "☕"
Historico_de_compras = {"comanda1": {'suco': 2, 'coxinha': 2, 'cafe': 1},}
Taxas = {"pix": 10, "credito_2x": 20, "credito_3x": 25, "boleto": 10}
produtos = {"☕": 2.50, "cafe": 2.50, "café": 2.50, "cafê": 2.50, "cafée": 2.50, "suco": 5.00, "coxinha": 5.00,"cochinha": 5.00, "orelha": 5.00,"orela":5.00, "bolo": 7,"bulo":7, "volo":7, "bôlo":7, "bólo":7,"bólô": 7 }
pix = 1
debito = 2
credito_2x = 3
credito_3x = 4
boleto = 5

loguin = False
menu_inicial = False


def Produtos():
    for produto, preço in produtos.items():
        print(f"{produto}: R$ {preço: .2f}")

def adicionar_produtos():
    nome_produto = input("digite o nome do produto: ")
    preço_produto = int(input("\ndigite o preço do produto: "))
    produtos[nome_produto] = preço_produto
    print("\nnovo produto adicionado!")

def Historico_compras():
    for nome_comanda, dados in Historico_de_compras.items():
        print(f"\n{nome_comanda}: {dados}")

def calcular_p (valor_produto,v_p):
    v_decimal = valor_produto / 100
    acrecimo = v_p * v_decimal
    return acrecimo

def desconto (total, v_p):
    v_decimal = v_p / 100
    redução = total * v_decimal
    return redução

while loguin == False:
    print(f"\nbem-vindo!\n\nja possui um usuario?\n\nSe sim, digite 'sim'!\nse não, digite 'não'!\n")

    entrada1 = input("possui usuario?: ").lower()

    if entrada1 == "sim":

        usuario = str(input("digite seu nome de usuario: ")).lower()

        if usuario in conta:

            senha = input("digite sua senha: ").lower()

            if conta[usuario] == senha:
                loguin = True
                print("\nloguin realizado com sucesso, bem-vindo")

                while loguin == True:

                    menu_inicial = True
                    while menu_inicial == True:
                        print("\n\n============ Menu Inicial ============\n\n------------iniciar compra------------\n---------Historico de compras---------\n---------------Produtos---------------\n----------Cadastrar produtos----------\n-----------------Sair-----------------\n\n==== Escolha uma das opções acima! ===\n")
                        Funções = str(input(": ")).lower()

                        if Funções == "iniciar compra":

                            comanda = {}
                            print("\nProdutos:\ncafe R$ 2.5\nsuco R$ 5.0\ncoxinha R$ 5.0\norelha R$ 5.0\nbolo R$ 7")


                           
                            while True:
                                produto = input("\nescolha um iten, ou digite 'finalizar' para fechar a conta: ").lower()
                                if produto == "finalizar":
                                    break
                                else:    
                                    if produto in produtos:
                                        quantidade = int(input("\nDigite a quantidade: "))
                                        if quantidade > 0:
                                            comanda[produto] = quantidade
                                        else:
                                            print(f"Você não pode adicionar: {quantidade} {produto}")

                                    else:
                                        print("Produto não disponivel")
                            total = sum(produtos[produto] * quantidade for produto, quantidade in comanda.items())
                            print(f"\ncomanda finalizada. total a pagar: R$", total)
                            comanda["Total"] = total
                            print(comanda)
                            forma_Pagamento = input(f"\nDeseja proseguir?\n\n Para continuar digite 'sim'!\nPara retornar digite não\n").lower()

                            if forma_Pagamento == "sim": 
                                print(f"\nformas de pagamento - valores de acrescimo\n\n [{pix}] pix = 10%\n [{debito}] Debito = sem cobrança\n[{credito_2x}] Cartão de credito(2x) = 5%\n [{credito_3x}] cartão de credito(3x) = 10%\n [{boleto}] boleto bancario = 12%" )
                                forma_Pagamento = int(input("\nescolha sua forma de pagamento"))


                                if forma_Pagamento == pix:
                                    acrecimo = calcular_p(total,10 )
                                    valor_total = total - acrecimo
                                    print(f"\no valor total da sua compra é: R$ {valor_total}")
                                    finalizar_compra = str(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [sim]!\nse não, digite [nao]!\n")).lower()
                                    
                                    if finalizar_compra == "sim":
                                       numero = len(Historico_de_compras) + 1
                                       Historico_de_compras[f"comanda{numero}"] = comanda.copy()
                                       print("\nHistórico de compras:")

                                    elif finalizar_compra == "não":
                                        break

                                    else:
                                        print("Valor invalido")

                                elif forma_Pagamento == credito_2x:
                                    acrecimo = calcular_p(total,5 )
                                    valor_total = total + acrecimo
                                    print(f"\no valor total da sua compra é: R$ {valor_total}")
                                    finalizar_compra = str(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [sim]!\nse não, digite [nao]!\n")).lower()
                                    
                                    if finalizar_compra == "sim":
                                       numero = len(Historico_de_compras) + 1
                                       Historico_de_compras[f"comanda{numero}"] = comanda.copy()

                                    elif finalizar_compra == "não":
                                        break

                                    else:
                                        print("Valor invalido")


                                elif forma_Pagamento == credito_3x:
                                    acrecimo = calcular_p(total,10 )
                                    valor_total = total + acrecimo
                                    print(f"\no valor total da sua compra é: R$ {valor_total}")
                                    finalizar_compra = str(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [sim]!\nse não, digite [nao]!\n")).lower()
                                    
                                    if finalizar_compra == "sim":
                                       numero = len(Historico_de_compras) + 1
                                       Historico_de_compras[f"comanda{numero}"] = comanda.copy()

                                    elif finalizar_compra == "não":
                                        break

                                    else:
                                        print("Valor invalido")


                                elif forma_Pagamento == debito:
                                    print(f"\no valor total da sua compra é: R$ {total}")
                                    finalizar_compra = str(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite [sim]!\nse não, digite [nao]!\n")).lower()
                                    
                                    if finalizar_compra == "sim":
                                       numero = len(Historico_de_compras) + 1
                                       Historico_de_compras[f"comanda{numero}"] = comanda.copy()

                                    elif finalizar_compra == "não":
                                        break

                                    else:
                                        print("Valor invalido")


                                elif forma_Pagamento == boleto:
                                    acrecimo = calcular_p(total,12)
                                    valor_total = total + acrecimo
                                    print(f"\no valor total da sua compra é: R$ {total}")
                                    finalizar_compra = str(input(f"\n\ndeseja finalizar a compra?\n\nSe sim, digite 'sim'!\nse não, digite 'não'!\n")).lower()
                                    if finalizar_compra == "sim":
                                        numero = len(Historico_de_compras) + 1
                                        Historico_de_compras[f"comanda{numero}"] = comanda.copy()
                                    

                                    elif finalizar_compra == "não":
                                        break

                                    else:
                                        print("Valor invalido")

                                else:
                                    print("opção invalida, escolha uma das opções acima!")
                                                    
                        elif Funções == "historico de compras":
                            for nome_comanda, dados in Historico_de_compras.items():
                                print(f"\n{nome_comanda}: {dados}")
                        elif Funções == "produtos":

                            Produtos()

                        elif Funções =="cadastrar produtos":

                            adicionar_produtos()

                        elif Funções == "sair":
                            deslogar = str(input("deseja desfazer o loguin?: ")).lower()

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

    elif entrada1 == "não":
        print(f"\ndeseja criar um usuario?\n\nSe sim, digite [sim]!\nSe não, digite [nao]!")
        entrada2 = input("\nCriar usuario?: ").lower()

        if entrada2 == "sim":
            usuario = str(input("\nEscolha um nome de usuario: ")).lower()
            if usuario in conta:
                print("Esse nome de usuario ja existe!")
            else:
                senha = input("Escolha uma senha: ").lower()

                conta[usuario] = senha
                
                print("\nNovo usuario adicionado com sucesso!\n\nRetorne ao menu inicial.")

        elif entrada2 == "não":
            print("Obrigado, ate mais tarde!")
    else:
        print("opção invalida! Escolha uma das opções acima!")
