paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolívia"]
pais = input("Insira o país que será removido da lista: ")
pais2 = input("Insira o país que será removido da lista: ")

for n in paises:
    if n.lower() == pais.lower():
        paises.remove(n)
        break

print(paises)

#Outro jeito de se fazer - o in ja percorre a lista sem precisar do for
if pais2 in paises:
    paises.remove(pais2)

#Vamos imprimir essa lista ordenada
print(sorted(paises))