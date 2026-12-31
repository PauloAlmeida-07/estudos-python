'''Um professor quer sortear um dos seus quatro alunos para apagar a lousa
Faça um prograna que o ajude, lendo o nome dos alunos e retornando o nome do escolhido.'''

from random import choice
a1 = input('primeiro aluno: ')
a2 = input('segundo aluno: ')
a3 = input('terceiro aluno: ')
a4 = input('quarto aluno: ')
lista = [a1, a2, a3, a4]
escolhido = choice(lista)
print('E o escolhido foi {}'.format(escolhido))
