#Criar um algoritmo para ler um tempo em segundos e fazer a impressão no console no seguinte formato:
#hora:minuto:segundos

try:
    segundos = int(input("Digite a quantidade de segundos: "))

    hora = segundos // 3600
    segundos_sobra_hora = segundos % 3600
    minutos = segundos_sobra_hora // 60
    segundos_sobra_minutos = segundos_sobra_hora % 60

    print(f"O horário é {hora} hora, {minutos} minutos e {segundos_sobra_minutos} segundos")

except ValueError:
    print("Valores inválidos, insira apenas números")



