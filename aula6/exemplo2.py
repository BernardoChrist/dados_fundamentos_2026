#nesse caso vamos usar o for para "varrer" a lista, e o if quando acharmos ele entra na estrutura e da o break

nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

for nome in nomes:
    if procurar.lower() == nome.lower():
        print("Nome encontrado")
        break

else:
    print("Nome não encontrado")