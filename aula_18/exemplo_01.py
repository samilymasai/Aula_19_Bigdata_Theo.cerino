import pandas as pd
import numpy as np


#obtendo os dados 

try:
    print('Obtendo os dados...')


    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
   
   # delimitando as variáveis
    df_roubo_veículo = df_ocorrencias[['munic', 'roubo_veiculo' ]]
 
    # agrupamento e quantificando as variáveis quantitativa  
    df_roubo_veículo = df_roubo_veículo.groupby('munic', as_index=False)['roubo_veiculo'].sum()


    # Ordenando em descrescente:
    df_roubo_veículo = df_roubo_veículo.sort_values(by='roubo_veiculo', ascending=False)
    print(df_roubo_veículo) 
   
     



except Exception as e: 
    print(f'Erro ao calcular as informações {e}.')

   # Obtendo informações 


try: 
   print('Obtendo informações a cerca dos roubos de veículos ...')
   array_roubo_veiculo = np.array(df_roubo_veículo['roubo_veiculo'])

   media_roubo_veículo = np.mean(array_roubo_veiculo)
   mediana_roubo_veículo = np.median(array_roubo_veiculo)
   distancia = abs((media_roubo_veículo - mediana_roubo_veículo) / mediana_roubo_veículo * 100)

   print('\nMedidas tendências Centrais')
   print(40*'=')
   print(f'Média {media_roubo_veículo}.')
   print(f'Mediana {mediana_roubo_veículo}.')
   print(f'Distância entre média e mediana: {distancia}%.')

   # Obtendo os quartis
   q1 = np.quantile(array_roubo_veiculo, 0.25)
   q2 = np.quantile(array_roubo_veiculo, 0.50)
   q3 = np.quantile(array_roubo_veiculo, 0.75)
   
   print('\nMedidas de Posição')
   print(40*'=')
   print(f'Q1: {q1}.')
   print(f'Q2: {q2}.')
   print(f'Q3: {q3}.')

 # menores 
   df_roubo_veículo_menores = df_roubo_veículo[df_roubo_veículo['roubo_veiculo']< q1]

   # maiores 
   df_roubo_veículo_maiores = df_roubo_veículo[df_roubo_veículo['roubo_veiculo']> q3]
  
   print('\n Municipios com menos roubos ')
   print(40 * '=')
   print(df_roubo_veículo_menores.sort_values(by='roubo_veiculo', ascending=True)) 

   print('\n Municipios com mais roubos ')
   print(40 * '=')
   print(df_roubo_veículo_maiores)
  
  

except Exception as e:
    print(f'Erro ao obter os dados {e}')



