#a tupla são definidas por parenteses, e seus dados não são mutáveis
#a tupla pode receber outra tupla dentro dela
pessoa = ("João", 23, "Solteiro", 73.4, ("Programador","Java"))

print(type(pessoa))
print(len(pessoa))

print(pessoa[0], pessoa[2], pessoa[4][0])