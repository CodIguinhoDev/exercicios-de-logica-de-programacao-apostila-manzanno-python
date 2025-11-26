# Ler quatro números inteiros e apresentar o resultado da adição e multiplicação, baseando-se na
# utilização do conceito da propriedade distributiva. Ou seja, se forem lidas as variáveis A, B, C, e D,
# devem ser somadas e multiplicadas A com B, A com C e A com D. Depois B com C, B com D e por fim
# C com D. Perceba que será necessário efetuar seis operações de adição e seis operações de
# multiplicação e apresentar doze resultados de saída


def lendoNumeros(numeroA, numeroB):
    resultadoSoma = numeroA + numeroB
    resultadoMultiplicacao = numeroA * numeroB
    return f"Soma: {numeroA} + {numeroB} = {resultadoSoma}\nMultiplicação; {numeroA} * {numeroB} = {resultadoMultiplicacao}"



primeiroNumero = int(input("Digite o primeiro número: "))
segundoNumero = int(input("Digite o segundo número: "))
terceiroNumero = int(input("Digite o terceiro número: "))
quartoNumero = int(input("Digite o quarto número: "))


print(lendoNumeros(primeiroNumero, segundoNumero))
print()
print(lendoNumeros(primeiroNumero, terceiroNumero))
print()
print(lendoNumeros(primeiroNumero, quartoNumero))
print()
print(lendoNumeros(segundoNumero, terceiroNumero))
print()
print(lendoNumeros(segundoNumero, quartoNumero))
print()
print(lendoNumeros(terceiroNumero, quartoNumero))