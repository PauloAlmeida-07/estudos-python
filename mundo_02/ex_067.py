'''Faça uma programa que mostre a tabuada de varu=ios números, um de cada vez, 
para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo. '''

print('\033[4;33;42mTABUADA DO ALMEIDA\033[m')
while True:
    n = int(input('Digite um número e veja sua tabuada: '))
    if n < 0:
        break
    for t in range (1, 11):
        print(f'{n} X {t} = {n * t}')
    print('>' * 21)
print('PROGRAMA ENCERRADO.')
