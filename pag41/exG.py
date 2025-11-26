# Ler 4 números e mostrar os divisíveis por 2 e 3


numeros = []

for i in range(4):
    valor = int(input(f"Digite o {i+1}º número: "))
    numeros.append(valor)

print("Números divisíveis por 2 e 3 ao mesmo tempo:")
for n in numeros:
    if n % 2 == 0 and n % 3 == 0:
        print(n)
