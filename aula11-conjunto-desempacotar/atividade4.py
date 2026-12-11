a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

#o comando union vai juntar as listas, ignorando as duplicatas
print(a.union(b))

#o comando difference vai listar os valores de 'b' que não estão na 'a'
print(b.difference(a))

#o comando intersection vai listar apenas os valores que são comuns nas duas listas
print(a.intersection(b))

#o comando symmetric vai listar os itens que não são em comum quando compara as duas listas
print(a.symmetric_difference(b))

