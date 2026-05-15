# pip install openpyxl --- para ler planilhas do excel 
import pandas as pd 

df_eletricos = pd.read_excel('vendas_eletronicos.xlsx')

# Primeiras
print(df_eletricos.head(10))


print('\nMaior Valor do Faturamento')
print(45 * '=')
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_eletricos['Faturamento Total (R$)'].max())


print('\nMenor Valor do Faturamento')
print(45 * '=')
print(df_eletricos['Faturamento Total (R$)'].min())


print('\nTotal de Unidades Vendidas')
print(45 * '=')
print(df_eletricos['Unidades Vendidas'].sum())


print('\nPreço Médio dos Produtos')
print(45 * '=')
media_precos = df_eletricos['Preço por Unidade (R$)'].mean()
print(f'Média: {media_precos}')


print('\nProdutos Acima da Média')
print(45 * '=')
media = df_eletricos['Faturamento Total (R$)'].mean()
print(df_eletricos[df_eletricos['Faturamento Total (R$)'] >= media])