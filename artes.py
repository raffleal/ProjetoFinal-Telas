pedidos = {

}

def add():
    pedido = int(input('\nDigite um código para seu pedido: '))
    print('\nSELEÇÃO DE MODELO')
    print('[1] - DTF (Estampado)\n[2] - Pintado a mão')
    tipo = int(input('Digite: '))
    if tipo == 1:
        tipo = 'DTF (Estampado)' 
        print('\nSELEÇÃO DE TAMANHO')
        print('[1] - 15x15 - R$ 100,00')
        print('[2] - 20x20 - R$ 120,00') 
        print('[3] - 25x25 - R$ 150,00')
        tamanho = int(input('Digite: '))
        if tamanho == 1:
            tamanho = '15x15'
            valor = 100
        elif tamanho == 2:
            tamanho = '20x20'
            valor = 120
        elif tamanho == 3:
            tamanho = '25x25'
            valor = 150
        print('\nDescreva sua tela abaixo: ')
        desc = input('')
    elif tipo == 2:
        tipo = 'Pintado a mão'
        print('\nSELEÇÃO DE TAMANHO')
        print('\n[1] - 20x20 - R$ 180,00')
        print('[2] - 25x25 - R$ 200,00')
        print('[3] - 30x30 - R$ 250,00')
        tamanho = int(input('Digite: '))
        if tamanho == 1:
            tamanho = '20x20'
            valor = 180
        elif tamanho == 2:
            tamanho = '25x25'
            valor = 200
        elif tamanho == 3:
            tamanho = '30x30'
            valor = 250
        print('\nDescreva sua tela abaixo: ')
        desc = input('')
        print('Pedido cadastrado com sucesso!! Kisses')
    else:
        print('ERRO! Digite um número entre 1 e 2.')
    pedidos[pedido] = [tipo, tamanho, valor, desc]

def vv():
    if not pedidos:
        print('\nNenhum pedido cadastrado ainda.')
        return

    print(f"{'\nCÓD':<5} | {'TIPO':<15} | {'TAMANHO':<8} | {'VALOR':<10} | {'DESCRIÇÃO'}")
    
    total = 0
    for codigo, info in pedidos.items():
        tipo_tela, tamanho, valor, desc = info
        total += valor
        print(f"{codigo:<5} | {tipo_tela:<15} | {tamanho:<8} | R$ {valor:<7.2f} | {desc}")
    print(f"VALOR TOTAL DOS PEDIDOS: R$ {total:.2f}")

    print('\nDeseja finalizar sua compra?')
    finalizar = input('Digite (S/n): ').upper()
    if finalizar == "S":
        print('\n*** SISTEMA DE PAGAMENTO ***')
        print('1 - PIX (5% OFF)')
        print('2 - Cartão de Débito (5% OFF)')
        print('3 - Cartão de Crédito')
        print('4 - Cartão de Crédito em 2x')
        print('5 - Cartão de Crédito em 4x (5% Juros)')
        pagamento = int(input('Digite: '))
        if pagamento == 1:
             off = total*0.05
             valorFinal = total - off
             print(f'O valor a ser pago é de: {valorFinal}')
        if pagamento == 2:
            off = total*0.05
            valorFinal = total - off
            print(f'O valor pago é de: {valorFinal}')
        if pagamento == 3:
            print(f'O valor pago é de: {total}')
        if pagamento == 4:
            parcela = total/2
            print(f'O valor final foi de: {total}, cada parcela custará: {parcela}')
        if pagamento == 5:
            juros = total*0.05
            valorFinal = total + juros
            parcelas = valorFinal / 4
            print(f'O valor final foi de: {total}, cada uma das 4 parcelas custará: {parcelas}')
    
def edit():
    print('\nEDIÇÃO DE PEDIDOS')
    chave = int(input('Digite o código do produto: '))
    if chave not in pedidos:
        print('PEDIDO INEXISTENTE!')
    elif chave in pedidos:
        print('\nMENU DE EDIÇÃO')
        print('[1] - Editar Tipo e Tamanho')
        print('[2] - Editar Descrição')
        edicao = int(input('Digite:'))
        if edicao == 1:
            print('[1] - DTF (Estampado)\n[2] - Pintado a mão')
            tipo = int(input('Digite: '))
            if tipo == 1:
                pedidos[chave][0] = 'DTF (Estampado)'
                print('\nTipo de tela alterado!')
                print('\nEDIÇÃO DE TAMANHO')
                print('\n[1] - 15x15 - R$ 100,00')
                print('[2] - 20x20 - R$ 120,00') 
                print('[3] - 25x25 - R$ 150,00')
                tamanho = int(input('Digite: '))
                if tamanho == 1:
                    pedidos[chave][1] = '15x15'
                    pedidos[chave][2] = 100
                if tamanho == 2:
                    pedidos[chave][1] = '20x20'
                    pedidos[chave][2] = 120
                if tamanho == 3:
                    pedidos[chave][1] = '25x25'
                    pedidos[chave][2] = 150
                print('Tamanhos e valor alterados com sucesso!')

            elif tipo == 2:
                pedidos[chave][0] = 'Pintado a mão'
                print('\nTipo de tela alterado!')
                print('\nEDIÇÃO DE TAMANHO')
                print('\n[1] - 20x20 - R$ 180,00')
                print('[2] - 25x25 - R$ 200,00')
                print('[3] - 30x30 - R$ 250,00')
                tamanho = int(input('Digite: '))
                if tamanho == 1:
                    pedidos[chave][1] = '20x20'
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
            pedidos[chave][3] = input('Digite a nova descrição: ')
            print('Descrição alterada com sucesso!')

def exc():
    print('\nCANCELAMENTO DE PEDIDOS')
    chave = int(input('Digite o código do pedido: '))
    if chave not in pedidos:
        print('PEDIDO INEXISTENTE!')
    elif chave in pedidos:
        pedidos.pop(chave)
        print('PEDIDO EXCLUÍDO COM SUCESSO!')
        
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
