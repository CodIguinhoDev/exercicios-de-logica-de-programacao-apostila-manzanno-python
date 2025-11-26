# Média com exame — aprovado com média ≥ 7, senão faz exame


nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
nota4 = float(input("Nota 4: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 7:
    print(f"Aluno aprovado direto! Média = {media:.2f}")
else:
    print(f"Média = {media:.2f}. Precisa de exame.")
    nota_exame = float(input("Digite a nota do exame: "))
    
    nova_media = (media + nota_exame) / 2
    
    if nova_media >= 5:
        print(f"Aluno aprovado em exame! Nova média = {nova_media:.2f}")
    else:
        print(f"Aluno reprovado mesmo após exame. Nova média = {nova_media:.2f}")
