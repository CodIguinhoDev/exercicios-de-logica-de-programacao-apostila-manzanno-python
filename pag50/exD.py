# Elaborar um programa que efetue o cálculo e no final apresente o somatório do número de grãos de
# trigo que se pode obter num tabuleiro de xadrez, obedecendo à seguinte regra: colocar um grão de
# trigo no primeiro quadro e nos quadros seguintes o dobro do quadro anterior. Ou seja, no primeiro
# quadro coloca-se 1 grão, no segundo quadro colocam-se 2 grãos (neste momento têm-se 3 grãos),
# no terceiro quadro colocam-se 4 grãos (tendo neste momento 7 grãos), no quarto colocam-se 8
# grãos (tendo-se então 15 grãos) até atingir o sexagésimo quarto (64o) quadro. Utilize variáveis do
# tipo real como acumuladores

graos = 1  

total = 0  

for casa in range(1, 65):
    total += graos          
    print(f"Casa {casa}: {graos} grãos") 
    graos *= 2             

print(f"Total de grãos no tabuleiro: {total}")