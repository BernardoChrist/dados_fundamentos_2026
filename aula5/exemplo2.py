#colocando o inicio e o fim do range
#o codigo vai passar pelo codigo ate entrar no if e dar um break
for i in range(1,6):
    if i == 3:
        break
    print(i)
print("Fim de programa")

#nesse caso ele vai entrar na posição 3 e vai pular, o continue vai fazer voltar para o for excluindo a posição 3
for numero in range(1,6):
    if numero == 3:
        continue
    print(numero)
print("Fim do programa")