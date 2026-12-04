#Calcule o IMC conforme tabela e fórmula abaixo:
# IMC = Peso / (Altura)^2

peso = float(input("\nDigite seu peso em quilos: "))
altura = float(input("Digite sua altura em metros: "))

imc = peso / (altura ** 2)

if imc < 18.5:  
    print(f"Seu IMC é {imc: .2f}, você está abaixo do peso normal")

elif 18.5 <= imc <= 24.9:  
    print(f"Seu IMC é {imc: .2f}, você está no peso normal")

elif 18.5 <= imc <= 24.9:  
    print(f"Seu IMC é {imc: .2f}, você está no peso normal")

else:
    print(f"Seu IMC é {imc: .2f}, você está acima do peso normal")
