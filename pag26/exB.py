# Ler o valor correspondente ao salário mensal (variável SM) de um trabalhador e também o valor do
# percentual de reajuste (variável PR) a ser atribuído. Apresentar o valor do novo salário (variável NS).


salario_mensal = float(input("Digite o salário mensal atual: "))

percentual_reajuste = float(input("Digite o percentual de reajuste (%): "))

novo_salario = salario_mensal + (salario_mensal * (percentual_reajuste / 100))

print("O novo salário é:", novo_salario)
