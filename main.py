import pandas as pd
def a(txt):
    print('-'*30)
    print(txt)

df = pd.DataFrame({
    'data': [
        '01-01-2026', '02-01-2026', '03-01-2026', '04-01-2026', '05-01-2026', '06-01-2026', '07-01-2026', '08-01-2026', '09-01-2026', '10-01-2026', '11-01-2026', '12-01-2026'
    ],
    'vendedor': [
        'Ana', 'Ana', 'Ana', 'Jorge', 'Jorge', 'Jorge', 'Felipe', 'Felipe', 'Felipe', 'Maria', 'Maria', 'Maria'
    ],
    'produto': [
        'CPU', 'Monitor', 'Teclado', 'Mouse', 'CPU', 'CPU', 'Mouse', 'Mouse', 'Teclado', 'Notebook', 'Tablet', 'Tablet'
    ],
    'quantidade': [
        1, 3, 3, 2, 1, 4, 7, 3, 6, 1, 2, 3
    ],
    'preco': [
        1100, 120, 80, 75, 1100, 1100, 75, 75, 80, 2300, 1400, 1400
    ]
})
df['data'] = pd.to_datetime(df['data'])
print(df)

a('FATURAMENTO POR VENDEDOR')
df['faturamento'] = df['preco'] * df['quantidade']
print(df)

a('FATURAMENTO TOTAL')
faturamento_total = df['faturamento'].sum()
print(faturamento_total)

a('QUANTIDADE DE PRODUTOS')
quantidade_total = df['quantidade'].sum()
print(quantidade_total)

a('TICKET MÉDIO GERAL')
ticket_medio = faturamento_total / quantidade_total
print(ticket_medio)

a('FATURAMENTO POR PRODUTO')
df['faturamento_produto'] = df.groupby('produto')['faturamento'].transform('sum')
print(df)


a('RANKING DE VENDEDORES')
tot_vendedor = (df.groupby('vendedor').agg(faturamento_total=('faturamento', 'sum')))
tot_vendedor['rank_vendedor'] = tot_vendedor['faturamento_total'].rank(ascending=False, method='dense')
tot_vendedor = tot_vendedor.sort_values('faturamento_total',ascending=False).round(2)
print(tot_vendedor)

a('RANKING DE PRODUTOS')
tot_produtos = (df.groupby('produto').agg(faturamento_produtos=('faturamento', 'sum')))
tot_produtos['rank_produtos'] = tot_produtos['faturamento_produtos'].rank(ascending=False, method = 'dense')
tot_produtos = tot_produtos.sort_values('faturamento_produtos', ascending=False).round(2)
print(tot_produtos)

a('VENDEDORES QUE SUPERAM OU FICAM ABAIXO DA MÉDIA DE FATURAMENTO')
count_data = df['data'].count()
media_faturamento = faturamento_total / count_data
vendedor_fat_vend = df.groupby('vendedor')['faturamento'].sum()
vendedor_fat_med = vendedor_fat_vend > media_faturamento
print(vendedor_fat_med)

a('VENDEDOR COM MAIOR QUANTIDADE DE PRODUTOS VENDIDOS X MAIOR FATURAMENTO')
soma_prod_vend = df.groupby('vendedor')['quantidade'].sum().rank(ascending=False, method='dense')
top1_prod_vend = soma_prod_vend == 1
top1_fat_vend = vendedor_fat_vend = df.groupby('vendedor')['faturamento'].sum().rank(ascending=False, method='dense')
top1_fat_vend = top1_fat_vend == 1
rank_vend = pd.DataFrame({
    'top_quantidade': top1_prod_vend, 'top_faturamento': top1_fat_vend})
print(rank_vend)

a('PERCENTUAL DE PARTICIPAÇÃO DE CADA VENDEDOR')
fat_por_vendedor = df.groupby('vendedor')['faturamento'].sum()
participacao = ((fat_por_vendedor / faturamento_total) * 100).sort_values(ascending = False)
print(participacao)

a('PRODUTO QUE GEROU LUCRO X PRODUTO COM MAIS UNIDADES VENDIDAS')
prod_mais_fat = df.groupby('produto')['faturamento'].sum().rank(ascending=False, method='dense')
top1_prod_fat = prod_mais_fat == 1
prod_mais_vend = df.groupby('produto')['quantidade'].sum().rank(ascending=False, method='dense')
top1_mais_vend = prod_mais_vend == 1

rank_prod = pd.DataFrame({
    'top_lucro': top1_prod_fat, 'top_venda': top1_mais_vend})
print(rank_prod)

a('TICKET MÉDIO POR VENDEDOR')
fat_total_vend = df.groupby('vendedor')['faturamento'].sum()
qtd_total_vend = df.groupby('vendedor')['quantidade'].sum()
ticket_medio_vend = fat_total_vend / qtd_total_vend
print(ticket_medio_vend)


a('RESUMO')
resumo = df.groupby('vendedor').agg(
    faturamento_total = ('faturamento', 'sum'),
    quantidade_total = ('quantidade', 'sum'),
)
resumo['ticket_medio_vend'] = (resumo['faturamento_total'] / resumo['quantidade_total'])
resumo['participacao_percentual'] = ((fat_por_vendedor / faturamento_total) * 100)
print(resumo.sort_values('faturamento_total', ascending = False))
