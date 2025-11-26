# Ler uma temperatura em graus Fahrenheit e apresentá-la convertida em graus Celsius. A fórmula de
# conversão é C ← (F - 32) * (5/9) , sendo F a temperatura em Fahrenheit e C a temperatura em Celsius


print("FAHRENHEIT => CELSIUS")
print()


 
inputUsuario = int(input("Digite a temperatura em Fahrenheit: ").strip())

conversaoCelsius = (inputUsuario - 32) * (5 / 9)

print(f"A conversão de Fahrenheit para Celsius é: {conversaoCelsius}C")
