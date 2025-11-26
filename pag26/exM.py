# Elaborar um programa que efetue a leitura de três valores (A,B e C) e apresente como resultado final o
# quadrado da soma dos três valores lidos.

valor1 = int(input("Digite o primeiro valor: "))
valor2 = int(input("Digite o segundo valor: "))       
valor3 = int(input("Digite o terceiro valor: "))


somaQuadrados = valor1 + valor2 + valor3

quadrado = somaQuadrados * somaQuadrados

print(quadrado)