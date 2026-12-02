#Pedir o usuário para digitar um número e mostrar a tabuada desse número

numero = int(input("Digite um número: "))

multiplicador = 0
resultado = 0

while multiplicador <= 10:
    resultado = numero * multiplicador
    print(f"O número {numero} multiplicado por {multiplicador} é: {resultado}")
    multiplicador = multiplicador + 1
else:
    print("Fim do programa!")