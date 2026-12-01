# Vendas e Metas · Qlik Sense

Painel de vendas de uma rede de varejo de moda com 6 lojas: quanto cada loja e cada produto vendeu, quanto foi dado de desconto, como está a venda contra a meta diária e quem são os clientes.

> **Todos os dados são fictícios.** A rede "Loja Exemplo", os produtos, os clientes e os valores foram gerados pelo `gerar_dados.py`.

![Visão geral](prints/01-visao-geral.png)

| Lojas e produtos | Clientes e entrega |
|---|---|
| ![Lojas e produtos](prints/02-lojas-produtos.png) | ![Clientes e entrega](prints/03-clientes.png) |

O app pronto está em [`qlik/app/`](qlik/app/). O logo é carregado por URL deste repositório, então o `.qvf` abre igual em qualquer Qlik Sense.

## O que o app responde
- Quanto a rede vendeu (bruto e líquido), o ticket médio e quantas peças saíram
- Se cada loja está batendo a meta, mês a mês
- Quais lojas cresceram e quais caíram contra o ano anterior
- Quais produtos e tamanhos mais vendem e quanto se concede de desconto
- Onde estão os clientes (UF), faixa etária, sexo e prazo de envio da loja online

Detalhe das telas em [`qlik/telas.md`](qlik/telas.md) e das medidas em [`qlik/itens-mestres.json`](qlik/itens-mestres.json).

## Arquitetura
```
dados/Vendas e Meta.xlsx  ->  01_Extract.qvs  ->  dados/qvd/*.qvd  ->  02_App_VendasMetas.qvs  ->  app
(itens vendidos + meta)       (tipagem, valor bruto)                   (fato único + clientes + calendário)
```
- **Extract** lê as duas abas da planilha, tipa os campos, calcula o valor bruto e grava os QVDs.
- **App** junta vendas e metas numa **tabela fato única**: cada linha é um item vendido ou a meta de uma loja num dia. Com isso, a meta dos dias sem venda continua entrando nos totais, coisa que uma ligação por chave Data+Loja perderia. Os clientes viram uma dimensão com faixa etária, e o calendário é contínuo do primeiro ao último dia.

## Os dados fictícios
- 6 lojas (5 físicas em GO, SP, MG e DF, mais a online), 12 produtos com tamanhos, 2.200 clientes
- jan/2024 a dez/2025: cerca de 48 mil itens vendidos
- Sazonalidade de varejo (Dia das Mães, Black Friday, Natal), fim de semana mais forte, descontos maiores em liquidação
- Lojas com histórias diferentes: a online cresce mais de 20%, uma loja física cai
- Conferência: venda bruta de R$ 4,59 mi em 2024 e R$ 5,02 mi em 2025 (+9,6%), com 96,6% e 100,1% da meta

## Como rodar
1. `pip install openpyxl` e `python gerar_dados.py`
2. No Qlik Sense Desktop, crie as conexões de pasta `1 - Extract` → `dados` e `2 - QVD` → `dados\qvd`
3. Recarregue `qlik/01_Extract.qvs` e depois `qlik/02_App_VendasMetas.qvs`
4. Ou abra direto o app pronto em `qlik/app/` (itens mestres e telas já montados)

Feito por Lucas Souza e Silva · [Infolytics](https://www.infolytics.com.br) · [@dadoscomlucass](https://www.instagram.com/dadoscomlucass/)
