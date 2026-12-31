#Escreva um programa que leia um valor em metros e o exiba convertido em cm e mm.
medida = float(input('Digite a medida: '))
cm = medida * 100
mm = medida * 1000
dam = medida / 10
hm = medida / 100
km = medida / 1000
print('O valor de {}m equivale a {:.0f}cm e {:.0f}mm \n E tambem a {}dam , a {}hm e {}km .'.format(medida, cm, mm, dam, hm, km))
