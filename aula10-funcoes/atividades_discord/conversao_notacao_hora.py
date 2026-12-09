# Faça um programa que converta da notação de 24 horas para a notação de 12 horas. Por exemplo, o programa deve converter 14:25 em 2:25 P.M. A entrada é dada em dois inteiros. Deve haver pelo menos duas funções: uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. como um valor ‘A’ para A.M. e ‘P’ para P.M. Assim, a função para efetuar as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. Inclua um loop que permita que o usuário repita esse cálculo para novos valores de entrada todas as vezes que desejar.

#função para converter a hora em escala do relogio 12- AM PM
def converter_hora(hora, turno="A"):
    if hora == 0:
        hora_relogio_12 = 12
        turno = "A"

    elif hora < 12:
        hora_relogio_12 = hora
        turno = "A"

    elif hora == 12:
        hora_relogio_12 = hora
        turno = "P"

    else:
        hora_relogio_12 = hora - 12
        turno = "P"
    
    return hora_relogio_12, turno


#função para formatar a saída da hora
def exibir_hora(hora, minuto, turno):
    if turno == "A":
        periodo = "A.M."

    else:
        periodo = "P.M."

    print(f"Hora convertida: {hora}:{minuto:02d} {periodo}")

#vamos fazer o laço de repetição para chamar as duas funções dentro
#o usuario vai inputar o horário e minuto e depois adicionar nas funções
while True:
    hora = int(input("\nInforme a hora (0 a 23): "))
    minutos = int(input("Informe os minutos (0 a 59): "))

    #esse if vai validar os valores que o usuário digitar
    if 0 <= hora <= 23 and 0 <= minutos <= 59:
        #chamar a função converter_hora e salvar os dois valores do return dentro de duas novas variáveis
        #chamr a função exibir_hora e passar os parametros retornados da função anterior
        hora_convertida, turno = converter_hora(hora)
        exibir_hora(hora_convertida, minutos, turno)

        continuar = input("\nDeseja converter outro horário? (S/N): ").strip().lower()
        if continuar != "s":
            break
            
    else:
        print("\nHorário inválido")
        continue