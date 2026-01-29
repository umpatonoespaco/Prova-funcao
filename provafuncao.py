def media(numero1, numero2, numero3):
    soma = numero1 + numero2 + numero3
    resultado = soma / 3

    print(f'A média entre {numero1}, {numero2} e {numero3} é {resultado}')

media1 = int(input('Insira o primeiro número da média: \n'))
media2 = int(input('Insira o segundo número da média: \n'))
media3 = int(input('Insira o terceiro número da média: \n'))

media(media1, media2, media3)

