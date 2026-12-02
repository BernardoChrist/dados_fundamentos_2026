#Estudando laços de repetição

linguagem = "Python"

#o for percorre a palavra que esta dentro da variavel linguagem, ele vai por posição das letras, ex: posição 0 letra P, posição 1 letra y
for letra in linguagem:
    print(letra)

#ele conta 5 numeros, porém inicia-se no zero, todo indice é assim
for i in range(5):
    print(i)

for i in range(5):
    print(f"{i}-aula")