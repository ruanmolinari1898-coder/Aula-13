import pandas as pd

df_roupas = pd.read_excel('vendas_roupas.xlsx')

print('\nVisão Geral')
print(45 * '=')
print(df_roupas)


print('\nTotal de Peças Vendidas')
print(45 * '=')
print(df_roupas['Unidades Vendidas'].sum())


print('\nMédia dos Preços dos Produtos')
print(45 * '=')
media_precos = df_roupas['Preço por Unidade (R$)'].mean()
print(media_precos)


print('\nProduto com Maior Faturamento')
print(45 * '=')
print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_roupas['Faturamento Total (R$)'].max())


print('\nProduto com Menor Faturamento')
print(45 * '=')
print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmin(), 'Produto'])
print(df_roupas['Faturamento Total (R$)'].min())


print('\nProdutos com Baixo Nível de Satisfação')
print(45 * '=')
print(df_roupas[df_roupas['Satisfação'] == 'Baixo'])


print('\nProdutos com Faturamento Acima da Média')
print(45 * '=')
media = df_roupas['Faturamento Total (R$)'].mean()
print(df_roupas[df_roupas['Faturamento Total (R$)'] >= media])