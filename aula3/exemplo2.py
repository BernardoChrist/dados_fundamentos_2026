numero = int(input("Digite um numero: "))

#Nesse caso, estamos fazendo um exercicio para saber se o numero é impar ou par
#Usamos o % para descobrir o resto da operação. Ex: se numero for 4, será 4 dividido por 2, e o resto será zero
if numero % 2 == 0:
    print(f"O numero {numero} é par")
else:
    print(f"O {numero} é impar")