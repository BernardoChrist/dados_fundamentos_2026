#A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança (10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de pães e de broas, e depois calcular os dados solicitados.

paes = int(input("\nQuantos pães foram vendidos? "))
broas = int(input("\nQuantas broas foram vendidos? "))

paes_valor_total = paes * 0.50
broas_valor_total = broas * 5.00

poupanca = (paes_valor_total + broas_valor_total) * 0.1

print(f"\nVocê vendeu {paes} pães e {broas} broas.\nVocê vendeu R${paes_valor_total + broas_valor_total: .2f} de produtos")
print(f"Você deve guardar R${poupanca: .2f} na sua poupança")

