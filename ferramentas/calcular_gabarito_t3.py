# Números do gabarito do Treinamento 3 (base consolidada, Metric View, projeção).
# Uso: python3 -I ferramentas/calcular_gabarito_t3.py ambiente/dados
import csv, sys
from datetime import date, timedelta
from collections import Counter, defaultdict
d = sys.argv[1]
D = lambda s: date.fromisoformat(s) if s else None
coops = {r['id_cooperativa']: r['nome_cooperativa'] for r in csv.DictReader(open(f'{d}/cooperativas.csv'))}
coop = list(csv.DictReader(open(f'{d}/cooperados.csv')))
car = list(csv.DictReader(open(f'{d}/cartoes.csv')))
pos = list(csv.DictReader(open(f'{d}/posicao_credito_mensal.csv')))
last = max(p['data_referencia'] for p in pos)
cart_at = Counter(k['id_cooperado'] for k in car if k['situacao_cartao'] == 'Ativo')
cred = defaultdict(int); tom = set()
for p in pos:
    if p['data_referencia'] == last:
        tom.add(p['id_cooperado']); cred[p['id_cooperado']] = max(cred[p['id_cooperado']], int(p['dias_atraso']))
print("linhas base consolidada:", len(coop))
at = [c for c in coop if not c['data_desligamento']]
com = [c for c in at if cart_at[c['id_cooperado']] > 0]
print(f"ativos {len(at)} | ativos com cartão ativo {len(com)} = {len(com)/len(at):.2%}")
print(f"tomadores {len(tom)} | inadimplentes {sum(v>90 for v in cred.values())}")
for k in coops.values():
    a = [c for c in at if coops[c['id_cooperativa']] == k]; cc = [c for c in a if cart_at[c['id_cooperado']] > 0]
    print(f"  {k}: ativos {len(a)} | cartão ativo {len(cc)/len(a):.1%}")
# desligados com cartão ativo (deve ser 0)
print("desligados com cartão ativo:", sum(1 for c in coop if c['data_desligamento'] and cart_at[c['id_cooperado']] > 0))
# projeção linear simples (ativos fim de mês jan-dez/2026)
ys = []
for m in range(1, 13):
    eom = min(date(2026 + m // 12, m % 12 + 1, 1) - timedelta(days=1), date(2026, 12, 28))
    ys.append(sum(1 for c in coop if D(c['data_admissao']) <= eom and (not c['data_desligamento'] or D(c['data_desligamento']) > eom)))
n = len(ys); xs = list(range(n)); mx = sum(xs)/n; my = sum(ys)/n
b = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs); a = my - b*mx
print(f"tendência linear: +{b:.1f}/mês | projeção jan/27 {a+b*12:.0f} · fev/27 {a+b*13:.0f} · mar/27 {a+b*14:.0f}")
b2 = (ys[-1]-ys[-4])/3
print(f"últimos 3 meses: +{b2:.1f}/mês | projeção mar/27 {ys[-1]+3*b2:.0f}")
