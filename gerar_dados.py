"""
Vendas e Metas · rede de varejo FICTÍCIA ("Loja Exemplo")

Gera dados/Vendas e Meta.xlsx com duas abas, no mesmo formato usado pelo app:
  Planilha1  uma linha por item vendido (produto, tamanho, cliente, loja, data, quantidade, desconto, preço, envio)
  Meta       meta diária de venda bruta por loja

Período: jan/2024 a dez/2025 (o app compara 2025 contra 2024).
Tudo é inventado: lojas, produtos, clientes e valores.
Uso: pip install openpyxl && python gerar_dados.py
"""
import os
import random
from datetime import date, timedelta

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

random.seed(7)
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(AQUI, "dados"), exist_ok=True)

INICIO, FIM = date(2024, 1, 1), date(2025, 12, 31)
LOJAS = [  # id, nome, UF, peso de vendas, crescimento 2025 x 2024
    (1, "Loja Exemplo Centro", "GO", 1.00, 0.06),
    (2, "Loja Exemplo Shopping", "GO", 1.35, 0.11),
    (3, "Loja Exemplo Paulista", "SP", 1.55, 0.08),
    (4, "Loja Exemplo Savassi", "MG", 0.95, -0.04),
    (5, "Loja Exemplo Asa Sul", "DF", 0.85, 0.05),
    (6, "Loja Exemplo Online", "SP", 1.20, 0.22),
]
TAM_ROUPA, TAM_CALC = ["P", "M", "G", "GG"], ["36", "37", "38", "39", "40", "41", "42", "43"]
PRODUTOS = [  # id, nome, preço base, tamanhos, peso
    (101, "Camiseta Básica", 59.90, TAM_ROUPA, 3.0), (102, "Camisa Social", 149.90, TAM_ROUPA, 1.2),
    (103, "Calça Jeans", 189.90, TAM_ROUPA, 1.8), (104, "Bermuda Sarja", 119.90, TAM_ROUPA, 1.3),
    (105, "Vestido Midi", 219.90, TAM_ROUPA, 1.1), (106, "Jaqueta Corta-Vento", 279.90, TAM_ROUPA, 0.7),
    (107, "Moletom Canguru", 169.90, TAM_ROUPA, 1.0), (108, "Saia Plissada", 129.90, TAM_ROUPA, 0.8),
    (109, "Tênis Casual", 299.90, TAM_CALC, 1.2), (110, "Sandália Rasteira", 99.90, TAM_CALC, 0.9),
    (111, "Boné Aba Curva", 69.90, ["Único"], 0.7), (112, "Mochila Urbana", 199.90, ["Único"], 0.5),
]
CIDADES = {
    "GO": ["Goiânia", "Aparecida de Goiânia", "Anápolis", "Rio Verde"], "SP": ["São Paulo", "Campinas", "Santos", "Ribeirão Preto"],
    "MG": ["Belo Horizonte", "Contagem", "Uberlândia", "Juiz de Fora"], "DF": ["Brasília"],
    "RJ": ["Rio de Janeiro", "Niterói"], "PR": ["Curitiba", "Londrina"], "BA": ["Salvador"], "PE": ["Recife"], "RS": ["Porto Alegre"], "SC": ["Florianópolis"],
}
SAZ = {1: 0.85, 2: 0.82, 3: 0.92, 4: 0.95, 5: 1.12, 6: 1.0, 7: 0.97, 8: 0.96, 9: 0.95, 10: 1.0, 11: 1.32, 12: 1.45}
DIA_SEMANA = [0.85, 0.85, 0.9, 0.95, 1.1, 1.35, 0.7]  # seg..dom

# clientes: a maioria compra na loja da própria região; a loja online vende para o Brasil todo
clientes = []
for cid in range(1, 2201):
    uf = random.choices(list(CIDADES), [26, 30, 16, 9, 6, 4, 3, 2, 2, 2])[0]
    nasc = date(random.randint(1960, 2007), random.randint(1, 12), random.randint(1, 28))
    clientes.append((f"C{cid:05d}", random.choice(CIDADES[uf]), uf, nasc, random.choices(["F", "M"], [58, 42])[0]))
por_uf = {}
for c in clientes:
    por_uf.setdefault(c[2], []).append(c)

linhas, metas, lid = [], [], 100000
d = INICIO
while d <= FIM:
    for (loja_id, loja, uf, peso, cresc) in LOJAS:
        t = (d - INICIO).days / 365
        base = 9.0 * peso * SAZ[d.month] * DIA_SEMANA[d.weekday()] * (1 + cresc) ** t
        if d.month == 11 and 22 <= d.day <= 30:  # semana da Black Friday
            base *= 1.8
        n = max(0, int(random.gauss(base, base ** 0.5)))
        venda_bruta_dia = 0.0
        for _ in range(n):
            lid += 1
            p = random.choices(PRODUTOS, [x[4] for x in PRODUTOS])[0]
            tam = random.choices(p[3], [1, 2, 2, 1] if p[3] is TAM_ROUPA else [1] * len(p[3]))[0]
            if loja_id == 6:
                cli = random.choice(clientes)
            else:
                cli = random.choice(por_uf.get(uf) or clientes) if random.random() < 0.85 else random.choice(clientes)
            qtd = random.choices([1, 2, 3], [74, 20, 6])[0]
            desconto = random.choices([0, 0.05, 0.10, 0.15, 0.20, 0.30], [52, 16, 14, 8, 6, 4 if d.month in (1, 2, 11) else 1])[0]
            preco = round(p[2] * random.choice([1, 1, 1, 0.95, 1.05]), 2)
            envio = d + timedelta(days=random.randint(2, 7) if loja_id == 6 else random.choice([0, 0, 0, 1, 2]))
            linhas.append([lid, p[0], p[1], tam, cli[0], cli[1], cli[2], cli[3], cli[4], loja_id, loja, uf, d, qtd, desconto, preco, envio])
            venda_bruta_dia += qtd * preco
        # meta diária: tendência esperada da loja com variação (umas lojas batem, outras não)
        esperado = 9.0 * peso * SAZ[d.month] * DIA_SEMANA[d.weekday()] * 1.32 * 155
        metas.append([d, loja, round(esperado * (1.04 if d.year == 2024 else 1.10) * random.uniform(0.94, 1.06), 2)])
    d += timedelta(days=1)

wb = Workbook()
ws = wb.active
ws.title = "Planilha1"
ws.append(["ID", "ProdutoID", "Produto", "Tamanho", "ClienteID", "ClienteCidade", "ClienteUF", "DataNascimentoCliente", "SexoCliente",
           "LojaID", "Loja", "UF", "Data", "Qtd", "Desconto", "VlUnitario", "Data Envio"])
for l in linhas:
    ws.append(l)
wm = wb.create_sheet("Meta")
wm.append(["Data", "Loja", "Meta"])
for m in metas:
    wm.append(m)
for sh in (ws, wm):
    for cell in sh[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F2937")
for col in ("H", "M", "Q"):
    for cell in ws[col][1:]:
        cell.number_format = "dd/mm/yyyy"
for cell in wm["A"][1:]:
    cell.number_format = "dd/mm/yyyy"
wb.save(os.path.join(AQUI, "dados", "Vendas e Meta.xlsx"))

# resumo para conferir o app
tot = {}
for l in linhas:
    a = l[12].year
    tot.setdefault(a, [0.0, 0.0])
    tot[a][0] += l[13] * l[15]
    tot[a][1] += l[13] * l[15] * (1 - l[14])
meta_ano = {}
for m in metas:
    meta_ano[m[0].year] = meta_ano.get(m[0].year, 0) + m[2]
print(f"{len(linhas):,} itens vendidos · {len(clientes):,} clientes · {len(LOJAS)} lojas · {len(PRODUTOS)} produtos")
for a in sorted(tot):
    print(f"{a}: bruto R$ {tot[a][0]:,.2f} · líquido R$ {tot[a][1]:,.2f} · meta R$ {meta_ano[a]:,.2f} ({tot[a][0] / meta_ano[a] * 100:.1f}% da meta)")
print(f"crescimento bruto 2025 x 2024: {(tot[2025][0] / tot[2024][0] - 1) * 100:+.1f}%")
