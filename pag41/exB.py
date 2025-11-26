# b. Ler um inteiro e mostrar o módulo (valor positivo)

numero = int(input("Digite um número inteiro (positivo ou negativo): "))

if numero < 0:
    numero = numero * -1

print("O valor positivo (módulo) é:", numero)
