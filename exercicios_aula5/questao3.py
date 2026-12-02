#Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado o programa será finalizado somando o total dos números digitados e exibindo a média.
i = True
n = 0
soma = 0

while i == True:
    numero = float(input(f"Digite o {n + 1}º número: "))
    soma = soma + numero
    n = n + 1

    decisao = input("\nDigite 's' para continuar ou 'n' para finalizar: ")
    #if decisao.lower() != "s":
    if decisao != "s" and decisao != "S":
        i = False

#não tem a necessidade de colcoar o else, podemos apenas remover o tab de identação
else:
    media = soma / n
    print(f"\nO resultado da soma dos números é: {soma: 1f}\nA média desses valores é: {media: .2f}")

