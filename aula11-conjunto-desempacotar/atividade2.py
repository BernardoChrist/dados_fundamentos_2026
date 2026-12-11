usuario = {
    'nome': 'Mariana',
    'idade': 30,
    'endereco': {
        'rua':'rua bingen',
        'bairro': 'bingen'
    }
}

def apresentar(nome, idade, endereco):
    print(nome)
    print(idade)
    print(endereco)

#dentro da função nós chamamos o dicionario e suas chaves
apresentar(usuario['nome'], usuario['idade'], usuario['endereco']['rua'])

#quando for dicionario, vamos utilizar 2 asteristicos para chamar o dicionario em ordem
apresentar(**usuario)

#vamos fazer com lista, onde a quantidade de numeros dentro da variavel lista
#a quantidade dos valores da lista, tem que ser a mesma quantidade de parametros para receber
numeros = [10,20,4]

def somar(a,b,c):
    print(a+b+c)

somar(*numeros)