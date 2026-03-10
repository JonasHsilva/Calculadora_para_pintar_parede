#Faça um programa que leia a largura e a altura de uma parede
# em metros, calcule a sua área e a quantidade de tinta necessária 
# para intá-la, sabendo que cada litro de tinta, pinta uma área de 2m

larg = float(input('Largura da parede: '))
alt = float(input('Altura da parede: '))
área = larg * alt
print('Sua parede mede {}x{} e tem uma área de {}m².'.format(larg, alt, área))
tinta = área / 2
print('Para pintar sua parede você precisará de {}L de tinta.'.format(tinta))
