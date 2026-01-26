# Análise de Vendas com Pandas

## Descrição

Este projeto faz uma análise simples de vendas usando Python e Pandas. O objetivo é calcular indicadores básicos de negócio (KPIs), como faturamento, ticket médio e rankings de vendedores e produtos.

O projeto foi feito para fins de estudo e portfólio.

## Dataset

O DataFrame contém as seguintes colunas:

* **data**: data da venda
* **vendedor**: nome do vendedor
* **produto**: produto vendido
* **quantidade**: quantidade vendida
* **preco**: preço unitário do produto

A coluna **data** é convertida para o formato de data (`datetime`).

## KPIs Calculados

### Faturamento

O faturamento é calculado multiplicando o preço pela quantidade:

```python
faturamento = preco * quantidade
```

### Faturamento Total

Soma de todo o faturamento do período analisado.

### Quantidade Total Vendida

Soma de todas as quantidades vendidas.

### Ticket Médio Geral

Mostra quanto, em média, cada item vendido gerou de faturamento.

```python
ticket_medio = faturamento_total / quantidade_total
```

### Faturamento por Produto

Mostra o faturamento total de cada produto. Foi utilizado `groupby` com `transform` para manter todas as linhas do DataFrame.

### Ranking de Vendedores

Os vendedores são classificados de acordo com o faturamento total:

* Rank 1 → vendedor que mais faturou
* Ranking feito do maior para o menor faturamento

### Ranking de Produtos

Os produtos também são ranqueados com base no faturamento total.

### Vendedores acima ou abaixo da média de faturamento

Indica quais vendedores superam ou ficam abaixo da média do faturamento diário.

### Vendedor com maior quantidade de produtos vendidos x maior faturamento

Mostra, com flags booleanas, qual vendedor lidera em quantidade vendida e qual lidera em faturamento.

### Percentual de participação de cada vendedor

Mostra a contribuição percentual de cada vendedor sobre o faturamento total.

### Produto que gerou mais lucro x produto com mais unidades vendidas

Identifica os produtos líderes em faturamento e em quantidade vendida, com flags booleanas.

### Ticket Médio por Vendedor

Calcula o ticket médio individual de cada vendedor.

### Resumo Consolidado

Um DataFrame final com todas as métricas principais por vendedor:

* faturamento_total
* quantidade_total
* ticket_medio_vend
* participacao_percentual

## Técnicas Utilizadas

* `groupby`
* `agg`
* `transform`
* Criação de colunas
* `rank`
* `sort_values`
* `to_datetime`

## Objetivo

Este projeto tem como objetivo praticar:

* análise de dados com Pandas
* cálculo de KPIs
* organização básica de um código de análise
