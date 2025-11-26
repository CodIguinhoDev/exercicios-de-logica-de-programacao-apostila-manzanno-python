# Elaborar um programa que apresente como resultado o valor de uma potência de uma base
# qualquer elevada a um expoente qualquer, ou seja, de BE, em que B é o valor da base e E o valor
# do expoente. Observe que neste exercício não pode ser utilizado o operador de exponenciação do
# portuguol (^)

inputUser = int(input("Digite a potência: "))
inputUser2 = int(input("Digite o expoente: "))


if inputUser2 == 0:
    print(f"Todo número elevado a zero, é um!")

potencia = inputUser ** inputUser2
print(f"{potencia}")
