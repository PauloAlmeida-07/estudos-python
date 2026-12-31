'''Refaça o ex_035 (mundo 1) acrescentando o recurso de mostrar que tipo de triângulo será formado.
- Equilátero: todos os lados iguais
- isósceles: dois lados iguais
- Escaleno: todos os lados diferentes'''

r1 = int(input('Primeiro seguemento: '))
r2 = int(input('Segundo seguemento: '))
r3 = int(input('Terceiro seguemento: '))

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Esses seguementos FORMAM um triângulo!!')
    if r1 == r2 and r2 == r3: # no python tbem posso escrever assim >>>>> if r1 == r2 ==r3:
        print('\033[0;33;42mEQUILÁTERO\033[m')
    elif r1 != r2 != r3 != r1:
        print('\033[0;35;41mESCALENO\033[m')
    else:
        print('\033[4;36;43mISÓSCELES\033[m')

else:
    print('Esses seguementos NÃO formam um triângulo!!!')
