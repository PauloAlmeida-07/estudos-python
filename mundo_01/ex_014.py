#Escreva um programa que converta uma temperatura de graus Celsius e converta para graus Fahrenheit.

celsius = int(input('Digite a temperatura em graus Celsius: '))
conversao = (celsius * 1.8) + 32
print('A temperatura {} Celsius equivale a {} fahrenheit.'.format(celsius, conversao))
