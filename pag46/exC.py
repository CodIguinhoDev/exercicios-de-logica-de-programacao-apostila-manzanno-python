# Elaborar um programa que apresente no final o somatório dos valores pares existentes na faixa de
#  1 até 500

contagem = 1
soma = 0

while contagem <= 500:
    if contagem % 2 == 0:
        soma = soma + contagem
        print(f"Valores pares somados: ", soma)
    contagem +=1