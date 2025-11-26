# Apresentar o total da soma obtida dos cem primeiros números inteiros (1+2+3+4+...+98+99+100).

contagem = 1
soma = 0

while contagem <= 100:
    soma = soma + contagem
    print(soma)
    contagem +=1