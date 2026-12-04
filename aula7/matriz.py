#matriz é um conjunto de linhas e colunas, são várias listas juntas

matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print(matriz)

#temos uma matriz 3 por 3, o1 numero será a linha e o segundo será a coluna
print(matriz[0][1])

#metodo para percorrer uma matriz
#sempre vai percorrer linha primeiro, vai iniciar na posição [0,0] e vai para [0,1] depois [0,2], depois [1,0], depois [1,1]
for linha in matriz:
    #aqui nós iremos utilizar para percorrer a linha
    for elemento in linha:
        print(elemento)
    print(linha)

#para acrescentar item na matriz podemos usar o apend e insert
#vai adicionar 
matriz.append([10,20,30])
