hora = int(input("Digite o valor de hora (0 a 23)"))

if hora >= 8 and hora <=  12:
    print("Horário comercial")

elif hora >= 13 and hora <= 14:
    print("Horário de almoço")

elif hora >= 15 and hora <= 18:
    print("Horário comercial")

else: 
    print("Horário de descanso")