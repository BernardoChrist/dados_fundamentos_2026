#Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovado caso contrário deverá ser exibida a mensagem reprovado.

print("Iremos calcular sua média a partir das suas 4 notas.")
nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
nota3 = float(input("Digite sua terceira nota: "))
nota4 = float(input("Digite sua quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4)/4

if media >= 7:
    print(f"Sua média é {media: .2f}. Você está aprovado.")

else: 
    print(f"Sua média é {media: .2f}. Você está reprovado.")