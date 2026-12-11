import pandas as pd

dados = {
    'nome': ['Alice','Bernardo','Daniel','Adriana','Roberto'],
    'idade': [25,30,50,23,18],
    'media': [10.0,8.0,7.5,9.5,6.0]
}

dataframe = pd.DataFrame(dados)
print(dataframe)