#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.

real = float(input('Digite o valor em Reais que voc tem em sua carteira: R$: '))
dolar = real / 5.74
print('Com o valor de R${:.2f} em sua carteira\n Você compra ${:.2f} .'.format(real, dolar))
