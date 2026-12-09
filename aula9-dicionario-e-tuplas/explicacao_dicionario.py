#estrutura mutavel, criada em pares

aluno = {
    "nome": "Antonio",
    "idade": 25,
    "curso": "Programação"
}

print(aluno)

#Imprimindo os dados de dentro
print(aluno["nome"], aluno["curso"])

#modificar o nome do curso
aluno["curso"] = "Programação em Python"
print(aluno["curso"])

#adicionando um campo
aluno["peso"] = 80
aluno["ativo"] = True

print(aluno)

#Aqui nos vamos percorrer a lista e imprimir apenas os valores, e não vamos imprimir as chaves
for a in aluno.values():
    print(a)

#Vamos adicionar um campo usando o update
aluno.update({"bairro": "Centro", "uf": "RJ"})
print(aluno)

#para trazer apenas as chaves/colunas
print(aluno.keys())

#metodo get é muito usado para mostrar o valor de uma coluna
print(aluno.get("nome"))

#popular um dicionário com input, criamos um vazio e vamos alimentar ele atraves do input.
#tem que ir adicionando chave por chave
aluno2 = {}

aluno2['nome'] = input("Digite o seu nome: ")
aluno2['idade'] = int(input("Digite a sua idade: "))
aluno2['curso'] = input("Digite seu curso: ")
print(aluno2)

