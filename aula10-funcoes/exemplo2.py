def saudacao(nome):
    print(f"Olá {nome}")


saudacao("Bernardo")

def somatoria(numero1, numero2):
    soma = numero1 + numero2
    print(f"Essa é o valor: {soma}")


somatoria(25,25)

#declarando o str pois o conteudo será transofrmado em string, seja numero ou texto
def saudacao_str(nome:str):
    print(f"Saudação de nome: {nome}")

saudacao_str("Bernardo")