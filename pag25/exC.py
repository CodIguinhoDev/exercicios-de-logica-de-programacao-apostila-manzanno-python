# Calcular e apresentar o valor do volume de uma lata de óleo, utilizando a fórmula:
# volume = 3.14 * raio² * altura

import math

print("Calculando volume de lata de óleo")
print()

inputAltura = float(input("Insira a altura da lata de óleo: "))
inputRaio = float(input("Insira o raio da lata: "))

volume = math.pi * inputRaio * inputRaio  * inputAltura 

resultado = print(f"O volume da lata é {volume:.1f}³")


'''IMPORTEI A BIBLIOTECA SÓ PARA CONHECIMENTO'''