# Efetuar o cálculo e a apresentação do valor de uma prestação em atraso, utilizando a fórmula
# PRESTACAO ← VALOR + (VALOR * TAXA/100) * TEMPO).

print("COBRANDO CALOTEIRO")
print()

inputUsuario = float(input("Insira o valor da sua prestação: ").strip())
inputTaxa = float(input("Digite o valor da taxa: ").strip())
inputTempo = float(input("Digite o tempo que a prestação está atrasada: ").strip())


formulaPrestacao = inputUsuario + (inputUsuario * inputTaxa / 100) * inputTempo

print(f"O valor da prestação é R${formulaPrestacao:.2f}")