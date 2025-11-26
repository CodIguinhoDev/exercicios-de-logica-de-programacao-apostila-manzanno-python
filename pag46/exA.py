# Apresentar os resultados de uma tabuada de multiplicar (de 1 até 10) de um número qualquer.

print("TABUADA")
print()
numeroUsuario = int(input("Digite um número: "))
contagem = 1
while contagem <= 10:
    print(f"{numeroUsuario} x {contagem} = {numeroUsuario * contagem}")
    contagem +=1