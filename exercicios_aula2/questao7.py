#Uma empresa deseja calcular o salário de seus funcionários.
#Solicite:
#Nome do funcionário.
# Salário-base.
# Quantidade de horas extras.
# Valor da hora extra.
#Calcule:
# Total de horas extras.
# Salário bruto.
# Desconto de 8% referente ao INSS (valor didático simplificado).
# Vale Transporte 6%
# Salário líquido.
#Apresente todos os valores formatados com duas casas decimais

nome_colaborador = input("Bom dia colaborador, qual o seu nome? ")
salario_base = float(input("Qual o seu salário base em reais? "))
quantidade_hora_extra = float(input("Quantidade de horas extras trabalhadas? "))
valor_hora_extra = float(input("Qual o valor da sua hora extra em reais? "))

salario_bruto = salario_base + (quantidade_hora_extra * valor_hora_extra)
desconto_inss = salario_bruto * 0.08
desconto_vale_transporte = salario_bruto * 0.06

salario_liquido = salario_bruto - (desconto_inss + desconto_vale_transporte)

print(f"\n\nBom dia senhor(a) {nome_colaborador}\n")
print(f"O seu total de horas extras trabalhadas é {quantidade_hora_extra: .2f}")
print(f"Seu salário bruto é de R${salario_bruto: .2f}")
print(f"Você teve R${desconto_inss: .2f} de desconto do INSS")
print(f"Você teve R${desconto_vale_transporte: .2f} de desconto do Vale Transporte\n")
print(f"Seu salário líquido é R${salario_liquido: .2f}")