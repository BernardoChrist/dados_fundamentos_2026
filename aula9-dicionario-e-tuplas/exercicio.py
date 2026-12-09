funcionarios = (
    ("Ana",5000),
    ("Cristina",9000),
    ("Arthur", 3500)
)

total_pago = 0

#Mostrar o total geral pago aos funcionarios
for f in funcionarios:

    total_pago += (f[1])

print(total_pago)