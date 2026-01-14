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
