import os
import json
import csv

lista_arquivos = os.listdir('\\residencia_dados\\aulas_python')
print(lista_arquivos)

texto = '{"nome":"Roni","curso":"Programação"}'
aluno = json.loads(texto)
print(aluno)

with open(r'\residencia_dados\alunos.csv', 'r', encoding='utf-8', newline='') as arquivo:
    leitor = csv.DictReader(arquivo)
    for aluno in leitor:
        print(aluno['nome'], aluno['nota'])