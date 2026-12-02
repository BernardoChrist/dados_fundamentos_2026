#printar os numeros que são pares de 1 ate 10

for i in range(1,10,2):
    print(i+1)

for i in range (0,11):
    if i % 2 == 0:
        print(i)

numero = 0
while numero < 11:
    if numero % 2 == 0:
        print(f"Numero {numero} é par")
    numero = numero + 1