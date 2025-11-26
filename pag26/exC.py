# Em uma eleição sindical concorreram ao cargo de presidente três candidatos (A, B e C). Durante a apuração dos votos foram computados votos nulos e votos em branco, além dos votos válidos para cada candidato. Deve ser criado um programa de computador que efetue a leitura da quantidade de votos válidos para cada candidato, além de efetuar também a leitura da quantidade de votos nulos e votos em branco. Ao final o programa deve apresentar o número total de eleitores, considerando votos válidos, nulos e em branco; o percentual correspondente de votos válidos em relação à quantidade de eleitores; o percentual correspondente de votos válidos do candidato A em relação à quantidade de eleitores; o percentual correspondente de votos válidos do candidato B em relação à quantidade de eleitores; o percentual correspondente de votos válidos do candidato C em relação à quantidade de eleitores; o percentual correspondente de votos nulos em relação à quantidade de eleitores; e por último o percentual correspondente de votos em branco em relação à quantidade de eleitores


votos_candidato_A = int(input("Digite a quantidade de votos para o candidato A: "))
votos_candidato_B = int(input("Digite a quantidade de votos para o candidato B: "))
votos_candidato_C = int(input("Digite a quantidade de votos para o candidato C: "))
votos_nulos = int(input("Digite a quantidade de votos nulos: "))
votos_brancos = int(input("Digite a quantidade de votos em branco: "))

total_eleitores = (votos_candidato_A +
                   votos_candidato_B +
                   votos_candidato_C +
                   votos_nulos +
                   votos_brancos)


percentual_votos_validos = ((votos_candidato_A + votos_candidato_B + votos_candidato_C) / total_eleitores) * 100
percentual_candidato_A = (votos_candidato_A / total_eleitores) * 100
percentual_candidato_B = (votos_candidato_B / total_eleitores) * 100
percentual_candidato_C = (votos_candidato_C / total_eleitores) * 100
percentual_votos_nulos = (votos_nulos / total_eleitores) * 100
percentual_votos_brancos = (votos_brancos / total_eleitores) * 100

print("\nRESULTADOS DA ELEIÇÃO")
print("Total de eleitores:", total_eleitores)
print(f"Percentual de votos válidos: {percentual_votos_validos:.2f}%")
print(f"Percentual de votos do candidato A: {percentual_candidato_A:.2f}%")
print(f"Percentual de votos do candidato B: {percentual_candidato_B:.2f}%")
print(f"Percentual de votos do candidato C: {percentual_candidato_C:.2f}%")
print(f"Percentual de votos nulos: {percentual_votos_nulos:.2f}%")
print(f"Percentual de votos em branco: {percentual_votos_brancos:.2f}%")
