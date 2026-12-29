# Recalcula os números do gabarito do Treinamento 2 (Lab 1, Lab 3 e divergências do Lab 4).
# Uso: python3 -I ferramentas/calcular_gabarito_t2.py ambiente/dados
import csv, sys
from datetime import date
from collections import Counter, defaultdict
d = sys.argv[1]
D = lambda s: date.fromisoformat(s) if s else None
coops = {r['id_cooperativa']: r['nome_cooperativa'] for r in csv.DictReader(open(f'{d}/cooperativas.csv'))}
coop = list(csv.DictReader(open(f'{d}/cooperados.csv'))); cid = {c['id_cooperado']: c for c in coop}
nome = lambda c: coops[c['id_cooperativa']]
# Q2 admissões 2026 por mês e cooperativa
piv = defaultdict(Counter)
for c in coop:
    if c['data_admissao'].startswith('2026'): piv[c['data_admissao'][:7]][nome(c)] += 1
print("Q2 2026 total por coop:", Counter({k: sum(piv[m][k] for m in piv) for k in coops.values()}).most_common())
print("Q2 2026 total por mês:", [(m, sum(piv[m].values())) for m in sorted(piv)])
print("Q2 linhas (mes x coop):", sum(len(piv[m]) for m in piv))
# Q4 inadimplência por cooperativa no último fechamento
pos = list(csv.DictReader(open(f'{d}/posicao_credito_mensal.csv')))
last = max(p['data_referencia'] for p in pos)
tom = defaultdict(set); ina = defaultdict(set); sal = Counter(); sal90 = Counter()
for p in pos:
    if p['data_referencia'] != last: continue
    k = nome(cid[p['id_cooperado']]); tom[k].add(p['id_cooperado']); sal[k] += float(p['saldo_devedor'])
    if int(p['dias_atraso']) > 90: ina[k].add(p['id_cooperado']); sal90[k] += float(p['saldo_devedor'])
ref = D(last)
ativos = Counter(nome(c) for c in coop if D(c['data_admissao']) <= ref and (not c['data_desligamento'] or D(c['data_desligamento']) > ref))
for k in sorted(tom, key=lambda k: -len(ina[k]) / len(tom[k])):
    print(f"Q4 {k}: inad {len(ina[k])} | tomadores {len(tom[k])} {len(ina[k])/len(tom[k]):.2%} | ativos {ativos[k]} {len(ina[k])/ativos[k]:.2%} | saldo {sal90[k]/sal[k]:.2%}")
# Lab 3: saldo somado em todos os fechamentos (erro de semiaditividade)
print(f"L3 saldo último fechamento: {sum(sal.values()):,.2f} | somando 12 fechamentos: {sum(float(p['saldo_devedor']) for p in pos):,.2f}")
# Lab 4 divergências
all_tom = {p['id_cooperado'] for p in pos}; all_ina = {p['id_cooperado'] for p in pos if int(p['dias_atraso']) > 90}
print(f"D1 sem filtro de data (cooperados distintos, 12 meses): {len(all_ina)}/{len(all_tom)} = {len(all_ina)/len(all_tom):.2%}")
rows = [p for p in pos if p['data_referencia'] == last]; r90 = sum(int(p['dias_atraso']) > 90 for p in rows)
print(f"D2 contando contratos em vez de cooperados (último fechamento): {r90}/{len(rows)} = {r90/len(rows):.2%}")
r90a = sum(int(p['dias_atraso']) > 90 for p in pos)
print(f"D3 linhas sem filtro de data: {r90a}/{len(pos)} = {r90a/len(pos):.2%}")
car = list(csv.DictReader(open(f'{d}/cartoes.csv')))
ativos_hoje = [c for c in coop if not c['data_desligamento']]
n_join = sum(1 for k in car if k['situacao_cartao'] == 'Ativo' and not cid[k['id_cooperado']]['data_desligamento'])
n_dist = len({k['id_cooperado'] for k in car if k['situacao_cartao'] == 'Ativo' and not cid[k['id_cooperado']]['data_desligamento']})
print(f"D4 'cooperados ativos com cartão ativo': COUNT(*) no JOIN = {n_join} | COUNT(DISTINCT) = {n_dist} | ativos hoje = {len(ativos_hoje)}")
n_any = len({k['id_cooperado'] for k in car if not cid[k['id_cooperado']]['data_desligamento']})
print(f"D4b ativos com qualquer cartão (inclui bloqueado/cancelado): {n_any}")
