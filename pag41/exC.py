# Média de 4 notas — aprovado com média ≥ 5

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 5:
    print(f"Aluno aprovado! Média = {media:.2f}")
else:
    print(f"Aluno reprovado! Média = {media:.2f}")
