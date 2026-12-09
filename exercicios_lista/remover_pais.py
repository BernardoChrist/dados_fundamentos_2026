#Digitar um país no input e procurar na lista maiúsculo ou minúsculo para remover

paises = ['Brasil', 'Argentina', 'China', 'Alemanha']

#vamos transformar o novo dado que está entrando em um titulo com as funções stripe e title. Vão fazer com que a primeira letra fique maiuscula
remover_pais = input("\nDigite o país que será removido: ").strip().title()

if remover_pais in paises:
    paises.remove(remover_pais)
    print(f"Pais removido\nNova lista: {paises}")

else:
    print("Pais não encontrado")

