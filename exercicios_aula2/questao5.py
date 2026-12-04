#Fazer um algoritmo para ler a distância percorrida em km e o total gasto de combustível
# no final deverá ser exibido o consumo médio do carro.

try:

    distancia = float(input("Insira a distancia percorrida em km: "))
    gasolina_gasta = float(input("Insira o quanto gastou de gasolina em litros: "))

    consumo_medio = distancia / gasolina_gasta

    print(f"O seu consumo médio é de {consumo_medio: .1f} quilometros por litro")

    if consumo_medio >= 9:
        print("O seu veículo é considerado econômico")

    else: print("O seu veículo é considerado beberrão")

except ValueError:
    print("Erro: digite apenas números inteiros.")
