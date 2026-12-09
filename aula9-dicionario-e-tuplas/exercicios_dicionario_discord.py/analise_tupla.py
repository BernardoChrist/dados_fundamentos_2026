#Analise a tupla
#numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
# Faça um programa que informe:
# Quantidade de elementos:
# Maior número:
# Menor número:
# Soma:
# Média:
# Quantidade de pares:
# Quantidade de ímpares:
# Quantidade de números maiores que 20:
# Quantidade de números menores que 10:

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

#Quantidade de elemento na tupla:
print(f"\nA tupla tem {len(numeros)} elementos\n")

#Maior numero da tupla:
maior_numero = max(numeros)
print(f"O maior número é: {maior_numero}\n")

#Menor numero da tupla:
menor_numero = min(numeros)
print(f"O menor número é: {menor_numero}\n")

# O total da Soma dos elementos da tupla
soma = 0

for numero in numeros:
    soma = soma + numero
print(f"O total da Soma dos elementos da tupla é: {soma}\n")

#A Média dos elementos da tupla:
media = soma / (len(numeros))
print(f"A média dos elementos da tupla é: {media}")

#Quantidade de numeros pares da tupla
pares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
print(f"A tupla possui {pares} números pares\n")

#Quantidade de numeros impares da tupla
impares = 0

for num in numeros:
    if num % 2 != 0:
        impares += 1
print(f"A tupla possui {impares} números impares\n")

# Quantidade de números maiores que 20:
maiores_que_vinte = 0

for numero in numeros:
    if numero > 20:
        maiores_que_vinte += 1
print(f"A tupla possui {maiores_que_vinte} números maiores que vinte\n")

# Quantidade de números menores que 10:
menores_que_dez = 0

for numero in numeros:
    if numero < 10:
        menores_que_dez += 1
print(f"A tupla possui {menores_que_dez} números menores que dez\n")