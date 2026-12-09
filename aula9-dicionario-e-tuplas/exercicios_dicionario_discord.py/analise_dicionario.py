# 2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.
# O programa deverá:

# Exibir todos os livros cadastrados e suas informações.
# Permitir pesquisar um livro pelo título.
# Permitir cadastrar um novo livro.
# Permitir alterar o autor de um livro cadastrado.
# Permitir excluir um livro do dicionário.
# Exibir a quantidade total de livros cadastrados.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

print("=" * 40)
print("Bem vindo a Biblioteca Código")
print("=" * 40)

print("O que você deseja?")
print("1 - Exibir todos os livros.\n2 - Perquisar um determinado livro.\n3 - Cadastrar um novo livro.\n4 - Alterar o nome do autor cadastrado.\n5 - Excluir um livro da biblioteca.\n6 - Ver a quantidade de livros da biblioteca.\n")
opcao_escolhida = int(input("Qual opção você deseja? Digite penas o numero: "))

match opcao_escolhida:
    case 1:
        # Exibir todos os livros cadastrados e suas informações.
        print("\nAqui estão todos os livro da nossa Biblioteca:\n")

        for titulo, detalhes in biblioteca.items():
            #vamos utilizar o get() para buscar dentro da biblioteca detalhes do livro.
            #utilizando a estrutura com a virgula para fazer um tratamento caso o campo esteja vazio
            autor = detalhes.get("autor", "Autor não informado")
            ano = detalhes.get("ano", "Ano não informado")
            status = detalhes.get("status", "Status desconhecido")

            print(f"   Título: {titulo}")
            print(f"   Autor : {autor}")
            print(f"   Ano   : {ano}")
            print(f"   Status: {status}")
            print("-" * 40)    

    case 2:
        # Permitir pesquisar um livro pelo título.

        #vamos usar as formatações de string para facilitar na comparação com os livros salvos na biblioteca.
        #o strip() vai remover os espaços e o lower() vai transformar todas as letras em minusculas
        nome_pesquisa = input("\nQual o nome do livro que você quer visualizar? ").strip().lower()
        encontrado = False

        for titulo, detalhes in biblioteca.items():
            #comparando o titulo em lower e strip com o nome da pesquisa que foi formatado
            if titulo.strip().lower() == nome_pesquisa:
                print(f"\nDados do livro - {titulo}:\n")
                print(f"Autor: {detalhes.get('autor')}")
                print(f"Ano: {detalhes.get('ano')}")
                print(f"Status: {detalhes.get('status')}")
                encontrado = True
                break

        if not encontrado:
            print("\nLivro não encontrado na biblioteca.")

    case 3:
        #Vamos cadastrar um novo livro
        print("\nCadastro do novo livro.")

        #vamos guardar os valores digitados pelo usuário dentro das variáveis criadas
        titulo = input("Título do livro: ").strip()
        autor = input("Autor do livro: ").strip()
        ano = int(input("Ano de publicação: ").strip())
        status = input("Status (Disponível/Emprestado): ").strip()

        #Agora vamos fazer a inserção dos dados dentro do dicionario de biblioteca
        biblioteca[titulo] = {
            "autor" : autor,
            "ano" : ano,
            "status" : status
        }

        print(f"\nLivro '{titulo}' cadastrado com sucesso!")

    case 4:
        #Vamos alterar o nome do autor
        print("\nVamos alterar o nome do autor de determinado livro.")

        #vamos guardar o nome do livro para verificar se ele esta na biblioteca
        livro_pesquisa = input("Digite o nome do livro que irá sofrer alteração: ").strip().lower()
        encontrado = False

        #vamos percorrer a lista com o for para depois compararmos os titulos
        for titulo, detalhes in biblioteca.items():
            if titulo.lower().strip() == livro_pesquisa:
                print(f"O livro '{titulo}' foi encontrado (Autor atual: {detalhes.get('autor')}).")
                novo_autor = input("Digite o nome do novo autor para o livro: ").strip()

                #vamos substituir o autor que estava gravado pelo novo
                detalhes["autor"] = novo_autor
                print(f"Autor atualizado com sucesso para '{novo_autor}'!")

                encontrado = True
                break

        if not encontrado:
            print("Livro não encontrado na biblioteca.")
