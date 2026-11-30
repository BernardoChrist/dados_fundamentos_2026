#Entre com alguns dados de uma pessoa nome, email, peso e altura e imprima os dados em uma única linha.

nome = input("Digite o seu nome: ")
email = input("Digite seu email: ")
peso = float(input("Digite seu peso em quilos: "))
altura = float(input("Digite sua altura em metros: "))

print(f"\nSeus dados pessoais são:\n" \
f"Seu nome é {nome}\n" \
f"Seu email é {email}\n" \
f"Seu peso é {peso: .2f} quilos\n" \
f"Sua altura é {altura: .2f} metros")