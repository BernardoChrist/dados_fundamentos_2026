#Um motorista deseja colocar no seu tanque X reais de gasolina. Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, e exibir quantos litros ele conseguiu colocar no tanque.

preco_gasolina = float(input("\nOlá motorista.\nQuanto você está pagando no litro da gasolina?"))
valor_pago = float(input("Quanto você pagou no total do abastecimento? "))

litros = valor_pago / preco_gasolina

print(f"\nVocê colocou {litros: .2f} litros de combustivel.")