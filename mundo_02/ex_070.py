'''Crie um programa que leia o nome e o preço de vários produtos. O programa
deverá perguntar se o usuário vai continuar. No final mostre:
- total da compra
- quantos produtos custaram mais de 1000
- o nome do produto mais barato'''

cont = 0
barato = 0
nome_barato = ' '
valor_alto = 0
total = 0
while True:
    produto = str(input('Nome do produto: '))
    valor = float(input('Valor do produto: '))
    total += valor
    if valor > 1000:
        valor_alto += 1
    if cont == 1:
        barato = valor
        nome_barato = produto
    else:
        if valor < barato:
            barato = valor
            nome_barato = produto
    continua = str(input('continuar cadastrando? (S para sim e N para não): ')).strip().upper()[0]
    while continua not in 'SN':
        continua = str(input('continuar cadastrando? (S para sim e N para não): ')).strip().upper()[0]
    if continua == 'N':
        break

    