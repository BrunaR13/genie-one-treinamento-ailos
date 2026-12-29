"""
Gera os dados FICTÍCIOS do treinamento Genie One (Ailos).

Tabelas geradas (CSV, em ./dados):
  - cooperativas.csv
  - postos_atendimento.csv
  - cooperados.csv
  - cartoes.csv
  - posicao_credito_mensal.csv   (foto mensal da carteira de crédito, 12 meses)

Nenhum dado é real. Nomes de cooperativas, postos e cidades são inventados
ou genéricos. Não há CPF, nome ou qualquer dado pessoal.

Uso:
    python3 gerar_dados.py            # gera em ./dados com semente fixa (42)
    python3 gerar_dados.py --seed 7   # outra semente

Somente biblioteca padrão do Python 3.9+.
"""

from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

DATA_CORTE = date(2026, 12, 28)          # último dia com movimento nos dados
INICIO_HISTORICO = date(2015, 1, 1)

COOPERATIVAS = [
    # id, nome, uf, peso (tamanho relativo)
    (1, "Cooperativa Vale Verde", "SC", 0.30),
    (2, "Cooperativa Serra Azul", "SC", 0.22),
    (3, "Cooperativa Rio Claro", "PR", 0.18),
    (4, "Cooperativa Litoral Sul", "RS", 0.16),
    (5, "Cooperativa Campos Gerais", "PR", 0.14),
]

CIDADES = {
    "SC": ["Blumenau", "Joinville", "Itajaí", "Brusque", "Lages", "Chapecó"],
    "PR": ["Curitiba", "Ponta Grossa", "Londrina", "Cascavel", "Guarapuava"],
    "RS": ["Porto Alegre", "Pelotas", "Caxias do Sul", "Rio Grande", "Torres"],
}

SEGMENTOS_PF = ["Pessoa Física - Varejo", "Pessoa Física - Alta Renda", "Produtor Rural"]
SEGMENTOS_PJ = ["Microempresa", "Pequena Empresa", "Média Empresa"]

PRODUTOS_CARTAO = ["Débito", "Crédito", "Múltiplo"]
MODALIDADES = ["Crédito Pessoal", "Consignado", "Financiamento de Veículo",
               "Capital de Giro", "Crédito Rural", "Cheque Especial"]


def fim_do_mes(d: date) -> date:
    prox = date(d.year + (d.month // 12), d.month % 12 + 1, 1)
    return prox - timedelta(days=1)


def ultimos_fechamentos(n: int) -> list[date]:
    """Últimos n fechamentos mensais completos antes da data de corte."""
    d = date(DATA_CORTE.year, DATA_CORTE.month, 1) - timedelta(days=1)  # 30/11/2026
    meses = []
    for _ in range(n):
        meses.append(d)
        d = date(d.year, d.month, 1) - timedelta(days=1)
    return sorted(meses)


def data_aleatoria(rng: random.Random, ini: date, fim: date) -> date:
    if fim <= ini:
        return ini
    return ini + timedelta(days=rng.randint(0, (fim - ini).days))


def data_admissao(rng: random.Random) -> date:
    """Admissões crescendo ao longo dos anos (mais recentes são mais frequentes)."""
    anos = list(range(INICIO_HISTORICO.year, DATA_CORTE.year + 1))
    pesos = [1.0 + 0.35 * i for i in range(len(anos))]
    ano = rng.choices(anos, weights=pesos)[0]
    ini = date(ano, 1, 1)
    fim = min(date(ano, 12, 31), DATA_CORTE)
    d = data_aleatoria(rng, ini, fim)
    # leve sazonalidade: mais admissões em mar-mai e ago-out (campanhas)
    if d.month in (3, 4, 5, 8, 9, 10) or rng.random() < 0.7:
        return d
    return data_aleatoria(rng, ini, fim)


def gerar(seed: int, saida: Path, n_cooperados: int) -> None:
    rng = random.Random(seed)
    saida.mkdir(parents=True, exist_ok=True)

    # ---------- cooperativas ----------
    with open(saida / "cooperativas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_cooperativa", "nome_cooperativa", "uf_sede"])
        for cid, nome, uf, _ in COOPERATIVAS:
            w.writerow([cid, nome, uf])

    # ---------- postos de atendimento ----------
    postos = []  # (id_posto, id_coop, nome, cidade, uf)
    pid = 100
    for cid, nome, uf, peso in COOPERATIVAS:
        n_postos = max(3, round(peso * 30))
        for i in range(n_postos):
            pid += 1
            cidade = rng.choice(CIDADES[uf])
            postos.append((pid, cid, f"PA {i + 1:02d} - {cidade}", cidade, uf))
    with open(saida / "postos_atendimento.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_posto", "id_cooperativa", "nome_posto", "cidade", "uf"])
        w.writerows(postos)
    postos_por_coop: dict[int, list[tuple]] = {}
    for p in postos:
        postos_por_coop.setdefault(p[1], []).append(p)

    # ---------- cooperados ----------
    cooperados = []
    pesos_coop = [c[3] for c in COOPERATIVAS]
    for i in range(1, n_cooperados + 1):
        coop = rng.choices(COOPERATIVAS, weights=pesos_coop)[0]
        posto = rng.choice(postos_por_coop[coop[0]])
        tipo = "PF" if rng.random() < 0.86 else "PJ"
        seg = rng.choice(SEGMENTOS_PF if tipo == "PF" else SEGMENTOS_PJ)
        adm = data_admissao(rng)
        deslig = None
        # ~14% desligados; nunca antes de 60 dias da admissão
        if rng.random() < 0.14 and (DATA_CORTE - adm).days > 60:
            deslig = data_aleatoria(rng, adm + timedelta(days=60), DATA_CORTE)
        situacao = "Desligado" if deslig else "Ativo"
        cooperados.append({
            "id_cooperado": 1_000_000 + i,
            "tipo_pessoa": tipo,
            "segmento": seg,
            "id_cooperativa": coop[0],
            "id_posto": posto[0],
            "data_admissao": adm,
            "data_desligamento": deslig,
            "situacao_cadastral": situacao,
        })

    with open(saida / "cooperados.csv", "w", newline="", encoding="utf-8") as f:
        campos = list(cooperados[0].keys())
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for c in cooperados:
            row = dict(c)
            row["data_admissao"] = c["data_admissao"].isoformat()
            row["data_desligamento"] = c["data_desligamento"].isoformat() if c["data_desligamento"] else ""
            w.writerow(row)

    # ---------- cartões ----------
    cartoes = []
    cid_cartao = 5_000_000
    for c in cooperados:
        recente = (DATA_CORTE - c["data_admissao"]).days <= 120
        prob = 0.55 if recente else 0.68
        if c["tipo_pessoa"] == "PJ":
            prob -= 0.15
        if rng.random() > prob:
            continue
        n = 1 if rng.random() < 0.8 else 2
        for _ in range(n):
            cid_cartao += 1
            fim_emissao = c["data_desligamento"] or DATA_CORTE
            emissao = data_aleatoria(rng, c["data_admissao"], min(fim_emissao, c["data_admissao"] + timedelta(days=400)))
            emissao = min(emissao, DATA_CORTE)
            cancel = None
            if c["data_desligamento"]:
                situacao = "Cancelado"
                cancel = c["data_desligamento"]
            else:
                r = rng.random()
                if r < 0.78:
                    situacao = "Ativo"
                elif r < 0.88:
                    situacao = "Bloqueado"
                else:
                    situacao = "Cancelado"
                    cancel = data_aleatoria(rng, emissao, DATA_CORTE)
            ult_tx = None
            if situacao == "Ativo" and rng.random() < 0.85:
                ult_tx = data_aleatoria(rng, max(emissao, DATA_CORTE - timedelta(days=200)), DATA_CORTE)
            cartoes.append([
                cid_cartao, c["id_cooperado"], rng.choice(PRODUTOS_CARTAO),
                emissao.isoformat(), situacao,
                cancel.isoformat() if cancel else "",
                ult_tx.isoformat() if ult_tx else "",
            ])
    with open(saida / "cartoes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_cartao", "id_cooperado", "produto", "data_emissao",
                    "situacao_cartao", "data_cancelamento", "data_ultima_transacao"])
        w.writerows(cartoes)

    # ---------- posição de crédito mensal (12 fechamentos) ----------
    fechamentos = ultimos_fechamentos(12)
    # meses de "aquecimento": a dinâmica de atraso roda desde 2023, mas só os
    # últimos 12 fechamentos são gravados (evita carteira começando sem atraso)
    todos_fechamentos = ultimos_fechamentos(48)
    contratos = []
    id_contrato = 9_000_000
    for c in cooperados:
        if rng.random() > 0.42:
            continue
        for _ in range(1 if rng.random() < 0.75 else 2):
            id_contrato += 1
            inicio = data_aleatoria(rng, max(c["data_admissao"], date(2023, 1, 1)), DATA_CORTE - timedelta(days=40))
            if inicio < c["data_admissao"]:
                inicio = c["data_admissao"]
            prazo = rng.choice([12, 24, 36, 48, 60])
            valor = round(rng.lognormvariate(9.3, 0.9), 2)  # mediana ~ R$ 11 mil
            perfil_risco = rng.random()  # quanto maior, mais propenso a atraso
            contratos.append((id_contrato, c, inicio, prazo, valor, perfil_risco))

    with open(saida / "posicao_credito_mensal.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["data_referencia", "id_contrato", "id_cooperado", "modalidade",
                    "data_contratacao", "valor_contratado", "saldo_devedor", "dias_atraso"])
        for (idc, c, inicio, prazo, valor, risco) in contratos:
            modalidade = rng.choice(MODALIDADES if c["tipo_pessoa"] == "PF" else ["Capital de Giro", "Cheque Especial", "Crédito Rural"])
            atraso = 0
            for ref in todos_fechamentos:
                if ref < inicio:
                    continue
                meses_decorridos = (ref.year - inicio.year) * 12 + (ref.month - inicio.month)
                if meses_decorridos >= prazo:
                    break  # contrato liquidado
                if c["data_desligamento"] and c["data_desligamento"] < ref:
                    break
                saldo = round(valor * max(0.0, 1 - meses_decorridos / prazo) * rng.uniform(0.97, 1.0), 2)
                # dinâmica simples de atraso, com piora leve no 2º semestre de 2026
                piora = 0.008 if ref >= date(2026, 7, 1) else 0.0
                if atraso == 0:
                    if rng.random() < (0.02 + piora) * (1 + 3 * risco):
                        atraso = rng.randint(5, 30)
                else:
                    if rng.random() < 0.35:
                        atraso = 0                     # regularizou
                    else:
                        atraso += rng.choice([28, 30, 31])
                if ref not in fechamentos:
                    continue
                w.writerow([ref.isoformat(), idc, c["id_cooperado"], modalidade,
                            inicio.isoformat(), f"{valor:.2f}", f"{saldo:.2f}", atraso])

    print(f"Dados gerados em {saida.resolve()}")
    print(f"  cooperados: {len(cooperados):,} | cartões: {len(cartoes):,} | contratos: {len(contratos):,}")
    print(f"  fechamentos de crédito: {fechamentos[0]} a {fechamentos[-1]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--cooperados", type=int, default=12000)
    ap.add_argument("--saida", type=Path, default=Path(__file__).parent / "dados")
    args = ap.parse_args()
    gerar(args.seed, args.saida, args.cooperados)
