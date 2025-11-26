# Elaborar um programa que calcule e apresente o volume de uma caixa retangular, por meio da fórmula
# VOLUME ← COMPRIMENTO * LARGURA * ALTURA.

def retangulo (comprimento, largura, altura):
    volume = comprimento * largura * altura
    return f"O volume da caixa é {volume}³"


usuarioInput1 = float(input("Comprimento: "))
usuarioInput2 = float(input("Largura: "))
usuarioInput3 = float(input("Altura: "))

print(retangulo(usuarioInput1, usuarioInput2, usuarioInput3))