# Elaborar um programa que efetue a apresentação do valor da conversão em real de um valor lido em
# dólar. O programa deve solicitar o valor da cotação do dólar e também a quantidade de dólares
# disponível com o usuário, para que seja apresentado o valor em moeda brasileira.


class ConversorDolar:
    def __init__(self, cotacao, quantidade_dolares):
        self.cotacao = cotacao
        self.quantidade_dolares = quantidade_dolares

    def converter_para_reais(self):
        return self.cotacao * self.quantidade_dolares



cotacao = float(input("Digite a cotação do dólar (em reais): "))
quantidade = float(input("Digite a quantidade de dólares que você tem: "))

conversor = ConversorDolar(cotacao, quantidade)
valor_em_reais = conversor.converter_para_reais()

print(f"Valor em reais: R$ {valor_em_reais:.2f}")