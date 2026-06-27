acumulador = 0
while True:
    sabor = input('\nEntre com o sabor desejado (PS/PD): ').upper()
    #Uso do upper() para que quando o cliente digitar PS em minusculo não de erro no código
    #Uso do \n para que de o espaçamento na saída de console
    if sabor != 'PS' and sabor != 'PD':
        print('Sabor inválido. Tente novamente')
        continue
    tamanho = input('Entre com o tamanho desejado (P/M/G): ').upper()
    if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
        print('Tamanho inválido. Tente novamente')
        continue
    if sabor == 'PS':
        if tamanho == 'P':
             valor = 30
             print('Você pediu uma Pizza Salgada Tamanho P: R$ 30,00')
        elif tamanho == 'M':
            valor = 45
            print('Você pediu uma Pizza Salgada Tamanho M: R$ 45,00')
        elif tamanho == 'G':
            valor = 60
            print('Você pediu uma Pizza Salgada Tamanho G: R$ 60,00')
    elif sabor == 'PD':
        if tamanho == 'P':
            valor = 34
            print('Você pediu uma Pizza Doce Tamanho P: R$ 34,00')
        elif tamanho == 'M':
             valor = 48
             print('Você pediu uma Pizza Doce Tamanho M: R$ 48,00')
        else:
            tamanho == 'G'
            valor = 66.00
            print('Você pediu uma Pizza Doce Tamanho G: R$ 66,00')
    acumulador += valor
    mais_alguma_coisa = input('\nDeseja pedir mais alguma coisa? (S/N): ')
    if mais_alguma_coisa == 'S':
        continue
    else:
        print(f'\nO valor total a pagar é: {acumulador:.2f}')
        #uso do 2f para que tenha duas casas decimais
        break
