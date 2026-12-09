
#utilizando o return para simplificar a função
def soma(a,b,c):
    #resultado= a+b+c
    #return resultado
    return a+b+c

print(f"Resultado:{soma(20,40,10)}")

#parametros nomeados
def cadastro(nome:str, idade:int):
    print(nome, idade)

cadastro(nome="Bernardo",idade=25)

#Parâmetros com valor default
def saudar(nome="Visitante"):
    print(nome)

saudar()
saudar("Bernardo")