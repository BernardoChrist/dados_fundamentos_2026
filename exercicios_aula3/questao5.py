#5) Implemente um programa que considera as seguintes opções para determinar se o usuário usará a fila preferencial ou a fila comum.
#O usuário usa a fila preferencial caso :
#● Possui mais de 65 anos : Usa fila preferencial
#● É deficiente físico : Usa fila preferencial
#● É gestante : Usa fila preferencial

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
condicao = int(input("Digite 1 se for gestante, 2 se for deficiente físico e 0 se não se encaixar nas opções anteriores: "))

if condicao == 1:
    print(f"\nOlá {nome}.\nVocê irá utilizar a fila preferêncial por ser gestante")

elif condicao == 2:
    print(f"\nOlá {nome}.\nVocê irá utilizar a fila preferêncial por ser deficiente")

elif idade >= 65:
    print(f"\nOlá {nome}.\nVocê irá utilizar a fila preferêncial por ser idoso(a)")

else: 
    print(f"\nOlá {nome}.\nVocê irá utilizar a fila única")