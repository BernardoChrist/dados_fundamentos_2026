#Vamos utilizar a entrada de dados
#Quando espera que o usário preencha uma variavel, utilizaremos o comando input e o Texto que irá aparecer para o usuário na tela/terminal

nome = input("Digite o seu nome:")

#Por padrão, a informação que o usuário adicionar, ela será guardada em Tipo String
#Para mudar o tipo, deve-se inserir a função falando qual o tipo virá a resposta, no ex abaixo é Int.
#Lembrando que a função fica fora do input, fechando os parenteses
idade = int(input("Digite a sua idade:"))

print(nome, idade)

#Quando queremos puxar o que foi inserido na variavel para dentro de um print, devemos utilizar a chaves para concatenar
#Para não ficar escrito por extenso o que esta dentro da chaves, deveremos utilizar o f de format, antes da frase
#Format vai fazer com que a informação armazenda dentro da variavel seja mostrada na tela
print(f"{nome} tem {idade} anos de idade")


print(type(nome),type(idade))



