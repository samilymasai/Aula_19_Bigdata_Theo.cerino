import pandas as pd
import numpy as np
df = pd.DataFrame()

try: 
    print('Obtendo dados...') 

    dados_csv =  'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(dados_csv, sep=';', encoding='iso-8859-1')
    estelionato = df_ocorrencias[['mes_ano','estelionato']]
    estelionato = estelionato.sort_values(by='estelionato' , ascending=True)
    estelionato = estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()

    print(estelionato)




except Exception as e:
    print(f' Erro {e}')
 
array_estelionato = np.array(estelionato['estelionato'])
media = np.mean(array_estelionato)
mediana = np.median(array_estelionato)
distancia = abs((media - mediana) / mediana * 100)

q1 = np.quantile(array_estelionato,  0.25)
q3 = np.quantile(array_estelionato,  0.75)

menor_estelionato = estelionato[estelionato['estelionato']< q1]
maior_estelionato = estelionato[estelionato['estelionato']> q3]

total =  estelionato['estelionato'].sum()
maior =  estelionato['estelionato'].max()
menor =  estelionato['estelionato'].min()
menor2 = df.loc[df['estelionato'].idxmin()]
perc_menor = menor2['estelionato'] / total * 100


print('\n Os maiores e menores estelionatos por mês e ano .')
print(80 * '=')
print(' O maiores')
print(maior_estelionato.sort_values(by='estelionato' , ascending=True))
print('Os menores')
print(menor_estelionato.sort_values(by='estelionato' , ascending=True))
print(menor)

