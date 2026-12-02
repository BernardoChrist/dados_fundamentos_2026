#Peça uma palavra ao usuário e conte quantas vogais ela possui

palavra = input("Digite uma palavra: ").strip().lower()
repetidor = 0

for i in palavra:
    #pode ser feito das duas formas abaixo
    #if i in "aeiouáéíóúâêôãõ":
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        repetidor = repetidor + 1

if repetidor == 0:
    print(f"A palavra '{palavra}' não possui vogal.")

elif repetidor == 1:
    print(f"A palavra '{palavra}' possui {repetidor} vogal.")

else: 
    print(f"A palavra '{palavra}' possui {repetidor} vogais")
