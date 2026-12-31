'''crie um programa que leia vários números inteiros pelo teclado.
No final da execução, o programa deve mostrar:
• A média entre todos os valores digitados.
• Qual foi o maior e o menor valor lido.
• O programa deve perguntar ao usuário se ele que ou não continuar a digitar os valores.'''

resposta = 'S'
soma = 0
quantidade = 0
media = 0
maior = 0
menor = 0
while resposta in 'Ss':
    n = int(input('Digite um número: '))
    soma += n
    quantidade += 1
    if quantidade == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    resposta = str(input('Vamos continuar? (S para sim e N para não) '))
media = soma / quantidade
print('Você digitou {} números, a média foi {},\nO maior número foi {}\nE o menor foi {}.'.format(quantidade, media, maior, menor))
