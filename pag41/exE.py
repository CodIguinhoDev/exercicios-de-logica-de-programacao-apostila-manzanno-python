# Equação do 2° grau (Bhaskara)

import math

A = float(input("Digite A: "))
B = float(input("Digite B: "))
C = float(input("Digite C: "))

if A == 0:
    print("Não é equação de segundo grau (A deve ser diferente de zero).")
else:
    delta = B**2 - 4*A*C

    if delta < 0:
        print("Não existem raízes reais para essa equação.")
    else:
        x1 = (-B + math.sqrt(delta)) / (2*A)
        x2 = (-B - math.sqrt(delta)) / (2*A)

        print("Raiz 1:", x1)
        print("Raiz 2:", x2)
