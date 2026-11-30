#Calcule a media de tres notas

nota1 = float(input("Insira sua primeira nota: "))
nota2 = float(input("Insira sua segunda nota: "))
nota3 = float(input("Insira sua terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print(f"Sua média é: {media: .1f}")

if 10 >= media >= 7:
    print("Você está aprovado!")

elif 6.9 >= media >= 4:
    print("Você está de recuperação!")

elif 3.9 >= media >=0:
    print("Você está reprovado!")

else: print("Não foi possível calcular sua média.")