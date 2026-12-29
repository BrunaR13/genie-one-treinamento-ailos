# Recalcula o gabarito da v1 a partir dos CSVs fictícios.
# Uso: python3 -I ferramentas/calcular_gabarito.py ambiente/dados

import csv, sys
from datetime import date, timedelta
from collections import Counter, defaultdict
d = sys.argv[1]
D=lambda s: date.fromisoformat(s) if s else None
coops={r['id_cooperativa']:r['nome_cooperativa'] for r in csv.DictReader(open(f'{d}/cooperativas.csv'))}
coop=list(csv.DictReader(open(f'{d}/cooperados.csv')))
for c in coop: c['adm']=D(c['data_admissao']); c['des']=D(c['data_desligamento'])
print("total", len(coop), Counter(coops[c['id_cooperativa']] for c in coop))
# M1
vv=[c for c in coop if c['id_cooperativa']=='1' and date(2026,8,1)<=c['adm']<=date(2026,12,31)]
print("M1 VV adm ago-dez:", len(vv), sorted(Counter(c['adm'].strftime('%Y-%m') for c in vv).items()))
print("M1 VV adm ago-dez PF:", sum(c['tipo_pessoa']=='PF' for c in vv))
vv_ativos=[c for c in vv if not c['des']]; print("M1 ainda ativos:", len(vv_ativos))
# M2
pos=list(csv.DictReader(open(f'{d}/posicao_credito_mensal.csv')))
refs=sorted({p['data_referencia'] for p in pos}); last=refs[-1]
def inad(ref, lim):
    s=set(p['id_cooperado'] for p in pos if p['data_referencia']==ref and int(p['dias_atraso'])>lim)
    return s
tomadores=set(p['id_cooperado'] for p in pos if p['data_referencia']==last)
ativos_ref=[c for c in coop if c['adm']<=D(last) and (not c['des'] or c['des']>D(last))]
for lim in (90,15,0):
    s=inad(last,lim)
    print(f"M2 ref {last} atraso>{lim}: {len(s)} | sobre ativos ({len(ativos_ref)}): {len(s)/len(ativos_ref):.2%} | sobre tomadores ({len(tomadores)}): {len(s)/len(tomadores):.2%}")
# VV only
vvids={c['id_cooperado'] for c in coop if c['id_cooperativa']=='1'}
s=inad(last,90)&vvids; t=tomadores&vvids; a=[c for c in ativos_ref if c['id_cooperativa']=='1']
print(f"M2 VV >90: {len(s)} | sobre ativos {len(s)/len(a):.2%} | sobre tomadores {len(s)/len(t):.2%}")
# evolução inad >90 sobre tomadores por mês
for r in refs:
    tom=set(p['id_cooperado'] for p in pos if p['data_referencia']==r); s=inad(r,90)
    print("  inad", r, len(s), f"{len(s)/len(tom):.2%}")
# saldo inadimplente
sal=sum(float(p['saldo_devedor']) for p in pos if p['data_referencia']==last); sal90=sum(float(p['saldo_devedor']) for p in pos if p['data_referencia']==last and int(p['dias_atraso'])>90)
print(f"M2 saldo >90 / carteira: {sal90:,.2f} / {sal:,.2f} = {sal90/sal:.2%}")
# M3
car=list(csv.DictReader(open(f'{d}/cartoes.csv')))
ativos_cartao=set(x['id_cooperado'] for x in car if x['situacao_cartao']=='Ativo')
ativo_uso=set(x['id_cooperado'] for x in car if x['situacao_cartao']=='Ativo' and x['data_ultima_transacao'] and D(x['data_ultima_transacao'])>=date(2026,12,28)-timedelta(days=90))
for ref in (date(2026,12,28), date(2026,12,29)):
    ini=ref-timedelta(days=90)
    novos=[c for c in coop if ini<c['adm']<=ref]
    n=sum(c['id_cooperado'] in ativos_cartao for c in novos); n2=sum(c['id_cooperado'] in ativo_uso for c in novos)
    print(f"M3 ref {ref} ({ini+timedelta(days=1)}..{ref}): novos {len(novos)} | cartão situação Ativo {n} ({n/len(novos):.1%}) | ativo c/ transação 90d {n2} ({n2/len(novos):.1%})")
# M4
m=date(2026,1,1)
for i in range(12):
    eom=(date(m.year+m.month//12, m.month%12+1,1)-timedelta(days=1)); eom=min(eom,date(2026,12,28))
    a=sum(1 for c in coop if c['adm']<=eom and (not c['des'] or c['des']>eom))
    print("M4", eom, a)
    m=date(m.year+m.month//12, m.month%12+1,1)
