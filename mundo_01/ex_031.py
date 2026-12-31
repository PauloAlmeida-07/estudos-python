'''Desenvolva um programa que pergunte a distância de uma viagem em km.
Calcule o preço da passagem, cobrando R$0,50 por km para viagens de até 200km e
R$0,45 para viagens mais longas.'''

distancia = float(input('Qual é a distancia da viagem? '))
print('Distância de {}km'.format(distancia))
valor = distancia * 0.50 if distancia <= 200 else distancia * 0.45
print('Sua passagem irá custar R${:.2f}'.format(valor))
