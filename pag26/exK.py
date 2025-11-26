# Elaborar um programa que efetue a apresentação do valor da conversão em dólar de um valor lido em
# real. O programa deve solicitar o valor da cotação do dólar e também a quantidade de reais disponível
# com o usuário, para que seja apresentado o valor em moeda americana


class Conversor:
    def __init__(self, cotacao, quantidadeReais):
        self.cotacao = cotacao
        self.quantidadeReais = quantidadeReais

    def converterParaDolares(self):
        return self.quantidadeReais / self.cotacao
    

cotacao = float(input("Digite a cotação do dólar (em reais): "))
quantidade = float(input("Digite a quantidade de reais que você tem: "))

conversor = Conversor(cotacao, quantidade)
valor_em_dolares = conversor.converterParaDolares()

print(f"Valor em dólar: $ {valor_em_dolares:.2f}")
