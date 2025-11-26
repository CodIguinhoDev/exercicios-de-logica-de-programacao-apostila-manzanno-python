# Elaborar um programa de computador que efetue a leitura de quatro valores inteiros (variáveis A, B, C e
# D). Ao final o programa deve apresentar o resultado do produto (variável P) do primeiro com o terceiro
# valor, e o resultado do produto (variável P) do primeiro com o terceiro valor, e o resultado da soma
# (variável S) do segundo com o quarto valor

# Leitura dos quatro valores inteiros
a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
c = int(input("Digite o valor de C: "))
d = int(input("Digite o valor de D: "))


p = a * c  
s = b + d  


print("Resultado do produto entre A e C:", p)
print("Resultado da soma entre B e D:", s)