# TRABALHO FINAL DA 1° FASE
# Equipe: Rafael Leal, Heloisa Pacheco, Mattheo Rabello e Maria Alice Fernandes


pedidos = {

}

def add(): # cria a função a ser usada no menu
    pedido = int(input('\nDigite um código para seu pedido: ')) # cria uma chave para o dicionário "pedidos"
    print('\nSELEÇÃO DE MODELO')
    print('[1] - DTF (Estampado)\n[2] - Pintado a mão')
    tipo = int(input('Digite: ')) # executa o menu para seleção de modelo
    if tipo == 1: 
        tipo = 'DTF (Estampado)' # se o tipo for DTF, o usuário escolhe o tamanho que já atribui também o valor, virando tanto o tamanho, modelo e valor itens do dicionário
        print('\nSELEÇÃO DE TAMANHO')
        print('[1] - 15x15 - R$ 100,00')
        print('[2] - 20x20 - R$ 120,00') 
        print('[3] - 25x25 - R$ 150,00')
        tamanho = int(input('Digite: ')) # escolhe o tamanho relativo SOMENTE ao modelo DTF escolhido
        if tamanho == 1: 
            tamanho = '15x15' # adiciona o tamanho do quadro à variável tamanho
            valor = 100 # adiciona o valor da tela à variavél valor 
        elif tamanho == 2:
            tamanho = '20x20'
            valor = 120
        elif tamanho == 3:
            tamanho = '25x25'
            valor = 150
        print('\nDescreva sua tela abaixo: ') 
        desc = input('') # pede para o usuário descrever como quer sua arte com detalhes
    elif tipo == 2:
        tipo = 'Pintado a mão' # se o tipo for Pintado a Mão, o usuário escolhe o tamanho que já atribui também o valor, virando tanto o tamanho, modelo e valor itens do dicionário
        print('\nSELEÇÃO DE TAMANHO')
        print('\n[1] - 20x20 - R$ 180,00')
        print('[2] - 25x25 - R$ 200,00')
        print('[3] - 30x30 - R$ 250,00')
        tamanho = int(input('Digite: '))  # escolhe o tamanho relativo SOMENTE ao modelo Pintado a Mão escolhido
        if tamanho == 1:
            tamanho = '20x20' # adiciona o tamanho do quadro à variável tamanho
            valor = 180 # adiciona o valor da tela à variavél valor
        elif tamanho == 2:
            tamanho = '25x25'
            valor = 200
        elif tamanho == 3:
            tamanho = '30x30'
            valor = 250
        print('\nDescreva sua tela abaixo: ')
        desc = input('') # pede para o usuário descrever como quer sua arte com detalhes
        print('Pedido cadastrado com sucesso!! Kisses')
    else:
        print('ERRO! Digite um número entre 1 e 2.') # caso o usuário digite outro número printa um erro no terminal
    pedidos[pedido] = [tipo, tamanho, valor, desc] # atribui todos os valores acima como itens do dicionário

def vv():
    if not pedidos: # caso o usuário não tenha realizado pedidos, um print aparece
        print('\nNenhum pedido cadastrado ainda.') 
        return

    print(f"{'\nCÓD':<5} | {'TIPO':<15} | {'TAMANHO':<8} | {'VALOR':<10} | {'DESCRIÇÃO'}") # cabeçalho
    
    total = 0
    for codigo, info in pedidos.items():
        tipo_tela, tamanho, valor, desc = info
        total += valor
        print(f"{codigo:<5} | {tipo_tela:<15} | {tamanho:<8} | R$ {valor:<7.2f} | {desc}") # informações de cada pedido separadas
    print(f"VALOR TOTAL DOS PEDIDOS: R$ {total:.2f}") # valor final

    print('\nDeseja finalizar sua compra?')
    finalizar = input('Digite (S/n): ').upper()
    if finalizar == "S":
        print('\n*** SISTEMA DE PAGAMENTO ***') # sistema de pagamento com 5 opções
        print('[1] - PIX (5% OFF)')
        print('[2] - Cartão de Débito (5% OFF)')
        print('[3] - Cartão de Crédito')
        print('[4] - Cartão de Crédito em 2x')
        print('[5] - Cartão de Crédito em 4x (5% Juros)')
        pagamento = int(input('Digite: '))
        if pagamento == 1: # cálculo de 5% de desconto
             off = total*0.05
             valorFinal = total - off
             print(f'O valor a ser pago é de: {valorFinal}')
        if pagamento == 2: # cálculo de 5% de desconto
            off = total*0.05
            valorFinal = total - off
            print(f'O valor pago é de: {valorFinal}')
        if pagamento == 3: # valor normal sem decréscimos ou acréscimos
            print(f'O valor pago é de: {total}')
        if pagamento == 4: # parcelado em duas vezes mas sem juros
            parcela = total/2 
            print(f'O valor final foi de: {total}, cada parcela custará: {parcela}')
        if pagamento == 5: # parcelado em 4x e com 5% de juros
            juros = total*0.05
            valorFinal = total + juros
            parcelas = valorFinal / 4
            print(f'O valor final foi de: {total}, cada uma das 4 parcelas custará: {parcelas}')
    
def edit():
    print('\nEDIÇÃO DE PEDIDOS')
    chave = int(input('Digite o código do produto: ')) # pede o código do pedido para o usuário
    if chave not in pedidos: # caso o código não tenha sido cadastro printa um erro
        print('PEDIDO INEXISTENTE!')
    elif chave in pedidos:
        print('\nMENU DE EDIÇÃO')
        print('[1] - Editar Tipo e Tamanho') # edita o modelo e consequentemente pede para o usuário um tamanho, podendo ser o mesmo ou algum novo
        print('[2] - Editar Descrição') # edita a descrição do pedido já feito
        edicao = int(input('Digite:'))
        if edicao == 1:
            print('[1] - DTF (Estampado)\n[2] - Pintado a mão')
            tipo = int(input('Digite: '))
            if tipo == 1:
                pedidos[chave][0] = 'DTF (Estampado)' #  altera o modelo para DTF
                print('\nTipo de tela alterado!')
                print('\nEDIÇÃO DE TAMANHO')
                print('\n[1] - 15x15 - R$ 100,00')
                print('[2] - 20x20 - R$ 120,00') 
                print('[3] - 25x25 - R$ 150,00')
                tamanho = int(input('Digite: '))
                if tamanho == 1:
                    pedidos[chave][1] = '15x15' # altera o tamanho para o selecionado e muda consequentemente o valor
                    pedidos[chave][2] = 100
                if tamanho == 2:
                    pedidos[chave][1] = '20x20'
                    pedidos[chave][2] = 120
                if tamanho == 3:
                    pedidos[chave][1] = '25x25'
                    pedidos[chave][2] = 150
                print('Tamanhos e valor alterados com sucesso!')

            elif tipo == 2:
                pedidos[chave][0] = 'Pintado a mão' # altera o modelo para pintado a mão
                print('\nTipo de tela alterado!')
                print('\nEDIÇÃO DE TAMANHO')
                print('\n[1] - 20x20 - R$ 180,00')
                print('[2] - 25x25 - R$ 200,00')
                print('[3] - 30x30 - R$ 250,00')
                tamanho = int(input('Digite: '))
                if tamanho == 1:
                    pedidos[chave][1] = '20x20' # altera o tamanho para o selecionado e conseuquentemente o valor
                    pedidos[chave][2] = 180
                if tamanho == 2:
                    pedidos[chave][1] = '25x25'
                    pedidos[chave][2] = 200
                if tamanho == 3:
                    pedidos[chave][1] = '30x30'
                    pedidos[chave][2] = 250
                print('Tamanhos e valor alterados com sucesso!')
        elif edicao == 2:
            print('EDIÇÃO DE DESCRIÇÃO')
            pedidos[chave][3] = input('Digite a nova descrição: ') # altera a descrição independente do tipo e tamanho do pedido
            print('Descrição alterada com sucesso!')

def exc():
    print('\nCANCELAMENTO DE PEDIDOS')
    chave = int(input('Digite o código do pedido: ')) # questiona o código do pedido
    if chave not in pedidos:
        print('PEDIDO INEXISTENTE!') # caso o pedido não exista ele alerta
    elif chave in pedidos:
        pedidos.pop(chave) # exclui toda a chave do pedido
        print('PEDIDO CANCELADO COM SUCESSO!')
        
nome = input('Digite seu nome: ')
while True:

    print('\n***** SISTEMA DE TELAS *****')
    print('[1] - Realizar Pedidos')
    print('[2] - Visualizar Pedidos')
    print('[3] - Editar Pedidos')
    print('[4] - Cancelar Pedidos')
    print('[5] - Sair do sistema')

    menu = int(input('Digite: '))

    if menu == 1:
        add()

    elif menu == 2:
        vv()

    elif menu == 3:
        edit()

    elif menu == 4:
        exc()

    elif menu == 5:
        print('Saindo do sistema...')
        break

    else:
        print('Opção inválida!')