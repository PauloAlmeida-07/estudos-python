'''Refaça o ex_009 (mundo 1), mostrando a tabuada de um número que o usuário escolher, só que agora utilizando um laço '''

n = int(input('Digite o número que você deseja saber a tabuada: '))
print('\033[4;31;44mTABUADA DO {}\033[m'.format(n))
print('*' * 33)
for i in range(0, 11):
    print('{} X {:2} = {}'.format(n, i, n * i))
