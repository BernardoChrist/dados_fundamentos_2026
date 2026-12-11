#Começar criando um conjunto vazio pq zero assentos estão ocupados
reservadas = set()

#vai receber um conjunto de assentos reservados
#também vai desenhar o mapa visual da sala

#o for 'l' vai percorrer as 10 filas e o for 'c' vai percorrer as 12 colunas de cada fila
def exibir_sala_cinema(assentos_reservados):
    for l in range(10):
        for c in range(12):
            #esse if (l, c) verifica se a coordenada atual esta no conjunto de reservadas
            #se estiver, imprime 1 (ocupado), senão, imprime 0 (livre). O end=" " mantém os números na mesma linha separados por espaço.
            if (l, c) in assentos_reservados:
                print(1, end=" ")
            else:
                print(0, end=" ")
        #quebra a linha e começa a próxima fila abaixo
        print()

#chamada da função com o conjunto vazio, onde as posições de linhas e colunas estão todas vazias - (linha, coluna) todas zero
exibir_sala_cinema(reservadas)

print("=" * 40)
print("Bem vindo ao Cine Código")
print("=" * 40)

while True:
    linha = int(input("\nDigite a linha do assento (0 a 9, ou negativo para sair): "))
    if linha < 0:
        break

    coluna = int(input("Digite a coluna do assento (0 a 11, ou negativo para sair): "))
    if coluna < 0:
        break

    if linha >= 10 or coluna >=12:
        print("\nO assento não existe.\nTente novamente.")  

    elif (linha, coluna) in reservadas:
        print("\nEsse assento já foi reservado\nTente novamente")
        
    else:
        #adiciona a tupla (linha, coluna) ao conjunto usando .add() e confirma a reserva.
        reservadas.add((linha,coluna))
        print("\nAssento reservado com sucesso")

    exibir_sala_cinema(reservadas)

total_assentos = 120
quantidade_reservados = len(reservadas)
quantidade_nao_reservados = total_assentos - quantidade_reservados

percentual_reservados = (quantidade_reservados / total_assentos) * 100
percentual_nao_reservados = (quantidade_nao_reservados / total_assentos) * 100
total_arrecadado = quantidade_reservados * 25.00

print("\n" + "=" * 40)
print("RELATÓRIO DE ENCERRAMENTO - CINE CÓDIGO")
print("=" * 40)
print(f"Assentos reservados:     {quantidade_reservados} ({percentual_reservados:.2f}%)")
print(f"Assentos não reservados: {quantidade_nao_reservados} ({percentual_nao_reservados:.2f}%)")
print(f"Total arrecadado:        R$ {total_arrecadado:.2f}")
print("=" * 40)
