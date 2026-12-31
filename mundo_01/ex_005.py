#faça um programa que leia um número inteiro e mostre na tela o seu sucessor e seu antecessor.
n = int(input('Digite um número inteiro: '))
sucessor = n + 1
antecessor = n - 1
print('O número digitado foi {}.\nSeu sucessor é {} e seu antecessor é {}.'.format(n, sucessor, antecessor))
