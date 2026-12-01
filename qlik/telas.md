# Telas do app · Vendas e Metas

Cabeçalho em todas as telas: título, filtros (Ano, Mês, Loja, Produto, UF do cliente) e o logo da Loja Exemplo à direita. Cores fixas por loja em todos os gráficos, na ordem das lojas: #2F5BFF, #D2683C, #0E9F8E, #8B5CF6, #D9467A, #B7791F. Só objetos nativos.

## 1. Visão geral
- KPIs: Total Bruto, Total Líquido, Ticket Médio por Item, Itens Vendidos, % da Meta (verde se ≥ 100%, vermelho se abaixo) e % Crescimento (contra o ano anterior)
- Vendido × Meta por mês: barras de Total Bruto e linha de Meta (mesma unidade, mesmo eixo)
- Vendido × Meta por loja: barras agrupadas de Total Bruto e Meta, com % da Meta no rótulo
- Participação por loja: barras horizontais de % das Vendas, ordenadas

## 2. Lojas e produtos
- Venda líquida por loja (barras ordenadas) e por produto (barras ordenadas)
- Tabela de crescimento por loja: Vendas Ano Anterior, Vendas Ano Atual e % Crescimento, com a cor do sinal
- KPI Itens Top 2 Produtos, com o nome dos 2 produtos no subtítulo
- Itens vendidos por tamanho (barras) e tabela Produto × Ano com Itens Vendidos e Total Bruto
- % Desconto por mês (linha)

## 3. Clientes e entrega
- Mapa de venda bruta por UF do cliente (campo ClienteUFMapa). Se o serviço de localização do Qlik não reconhecer, use barras por UF
- Venda por faixa etária (barras, na ordem da faixa) e por sexo
- KPIs: Clientes Ativos, Idade Média do Cliente e Prazo Médio de Envio (dias)
- Prazo médio de envio por loja (barras): a Loja Exemplo Online envia em 2 a 7 dias, as físicas em até 2
