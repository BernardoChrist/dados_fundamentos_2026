nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite a sua segunda nota: "))

media = (nota1 + nota2)/2

#esse .1f é para termos 1 casa decimal a mais
print(f"Sua média é: {media: .1f}")

if media >= 7:
    print("Você está aprovado")
elif media >= 5:
    print("Você está de recuperação")
elif media >= 9:
    print("Aprovado com mérito")
else:
    print("Reprovado")

