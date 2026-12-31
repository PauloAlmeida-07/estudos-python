'''Escreva um programa que leia a velocidade de um carro.
se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
A multa vai custar R$7,00 por cada km acima do limite.'''

radar = float(input('Qual foi a velocidade do carro? '))
if radar > 80:
    multa = radar - 80
    valor = multa * 7
    print('O veiculo foi MULTADO!!\nVocê ultrapassou o limite da via de 80km/h e deverá pagar R${:.2f} pela infrassão.'.format(valor))
else:
    print('O veiculo esta dentro do limite permitido da via.')
