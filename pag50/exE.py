# Elaborar um programa que efetue a leitura de 15 valores numéricos inteiros e no final apresente o
# total do somatório da fatorial de cada valor lido

import math

soma = 0  

for i in range(15):
    numero = int(input(f"Número {i+1}: "))
    fatorial = math.factorial(numero) 
    soma += fatorial  
    print(f"Número digitado: {numero} | Fatorial: {fatorial}")

print(f"\nSoma de todos os fatoriais: {soma}")
