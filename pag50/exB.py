# Elaborar um programa que apresente no final o somatório dos valores pares existentes na faixa de
# 1 até 500.

soma_pares = 0

for numeros_pares in range(1, 501):
    if numeros_pares % 2 == 0:
        soma_pares += numeros_pares 
        print(soma_pares)