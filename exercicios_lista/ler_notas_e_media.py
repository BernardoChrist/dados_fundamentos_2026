#Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.

notas = [7.4, 9.5, 5.9, 6.4]

nota_total = 0

for nota in notas: 
    nota_total = nota_total + nota

media = nota_total / 4

print(f"A sua méda é {media: .2f}")