# Recalcula o gabarito da v1 a partir dos CSVs fictícios.
# Uso: python3 -I ferramentas/calcular_gabarito_extras.py ambiente/dados

import csv, sys
from datetime import date
from collections import Counter
d=sys.argv[1]
D=lambda s: date.fromisoformat(s) if s else None
coops={r['id_cooperativa']:r['nome_cooperativa'] for r in csv.DictReader(open(f'{d}/cooperativas.csv'))}
postos={r['id_posto']:r['nome_posto'] for r in csv.DictReader(open(f'{d}/postos_atendimento.csv'))}
coop=list(csv.DictReader(open(f'{d}/cooperados.csv')))
cid={c['id_cooperado']:c for c in coop}
at=[c for c in coop if not c['data_desligamento']]
print("ativos hoje", len(at), Counter(coops[c['id_cooperativa']] for c in at).most_common())
print("ativos PF/PJ", Counter(c['tipo_pessoa'] for c in at))
vv26=[c for c in coop if c['id_cooperativa']=='1' and c['data_admissao'].startswith('2026')]
print("VV top postos adm 2026", Counter(postos[c['id_posto']] for c in vv26).most_common(5))
car=list(csv.DictReader(open(f'{d}/cartoes.csv')))
tot=Counter(coops[cid[x['id_cooperado']]['id_cooperativa']] for x in car)
bl=Counter(coops[cid[x['id_cooperado']]['id_cooperativa']] for x in car if x['situacao_cartao']=='Bloqueado')
print("bloqueados", [(k,bl[k],tot[k],f"{bl[k]/tot[k]:.1%}") for k in tot])
pos=[p for p in csv.DictReader(open(f'{d}/posicao_credito_mensal.csv')) if p['data_referencia']=='2026-11-30']
for tp in ('PF','PJ'):
    tom={p['id_cooperado'] for p in pos if cid[p['id_cooperado']]['tipo_pessoa']==tp}
    ina={p['id_cooperado'] for p in pos if cid[p['id_cooperado']]['tipo_pessoa']==tp and int(p['dias_atraso'])>90}
    print("inad",tp,len(ina),len(tom),f"{len(ina)/len(tom):.2%}")
allp=list(csv.DictReader(open(f'{d}/posicao_credito_mensal.csv')))
s=Counter()
for p in allp: s[p['data_referencia']]+=float(p['saldo_devedor'])
print("saldo mensal", [(k, round(v/1e6,2)) for k,v in sorted(s.items())])
