#aprendendo a usar a função main
#vamos utilizar diversas funções e depois chama-las em uma função mestre/principal, que é a main
#a main sempre é chamada usando o if __name__ == "__main__": main()

def cadastrar_usuario():
    print("Usuário cadastrado")

def listar_usuarios():
    print("Listar Usuário")

def sair():
    print("Encerrando o sistema")

def main():
    while True:
        print("\n===Menu===")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuário")
        print("3 - Sair")

        opcao = int(input("Escolha uma oção do Menu: "))

        if opcao == 1:
            cadastrar_usuario()

        elif opcao == 2:
            listar_usuarios()

        elif opcao == 3:
            sair()
            break

        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()
        

        