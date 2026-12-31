#Faça um algoritimo que leia o preço de um produto e mostre seu novo preço com 5% de desconto.

produto = float(input('Digite o valor do produto: R$'))
desconto = produto - (produto * 5 / 100)
print('Com o desconto de 5% o produto que custava {:.2f} passa a custar {:.2f}'.format(produto, desconto))
