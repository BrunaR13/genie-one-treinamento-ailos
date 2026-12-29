"""
Gera textos FICTÍCIOS de atendimento para o Lab 2 (AI Functions) do Treinamento 2.

Saída: ./dados/atendimentos.csv e ./dados/atendimentos_rotulados.csv (60 linhas com o motivo correto, usada no T3)
  id_atendimento, id_cooperado, data_atendimento, canal, motivo_registrado, texto_atendimento

- id_cooperado aponta para cooperados.csv do Treinamento 1 (../../ambiente/dados).
- motivo_registrado é o motivo que o "atendente" marcou. De propósito, ~15% está
  genérico ("Outros") ou errado, para comparar com o ai_classify no lab.
- Os textos não têm nome, CPF, telefone ou qualquer dado pessoal.

Uso:
    python3 -I gerar_atendimentos.py            # semente 42, 400 atendimentos
"""

from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).parent
COOPERADOS = AQUI.parent.parent / "ambiente" / "dados" / "cooperados.csv"

CANAIS = ["App", "Telefone", "Posto de atendimento", "Chat", "Ouvidoria"]
PESO_CANAIS = [0.35, 0.25, 0.2, 0.15, 0.05]

PRODUTOS = {
    "Cartão": ["cartão de crédito", "cartão de débito", "cartão múltiplo"],
    "Crédito": ["crédito pessoal", "financiamento de veículo", "consignado", "capital de giro"],
    "Conta corrente": ["conta corrente", "tarifa da conta", "extrato"],
    "PIX": ["PIX", "chave PIX", "transferência PIX"],
    "Atendimento": ["atendimento no posto", "atendimento pelo telefone", "aplicativo"],
}

TEMPLATES = {
    "Cartão": [
        "Meu {produto} foi bloqueado no dia {data} quando tentei pagar uma compra de R$ {valor}. Preciso desbloquear com urgência.",
        "Apareceu uma compra de R$ {valor} no {produto} que eu não reconheço, feita em {data}. Quero contestar.",
        "Solicitei a segunda via do {produto} em {data} e até agora não chegou.",
        "O limite do meu {produto} foi reduzido sem aviso. Antes era R$ {valor}.",
        "Quero aumentar o limite do {produto} para R$ {valor}.",
    ],
    "Crédito": [
        "Gostaria de simular um {produto} de R$ {valor} em 36 parcelas.",
        "A parcela do meu {produto} que venceu em {data} veio com valor errado, R$ {valor}.",
        "Quero antecipar o pagamento do {produto}. O saldo hoje é de R$ {valor}.",
        "Pedi um {produto} de R$ {valor} em {data} e ainda não tive resposta da análise.",
        "Estou com dificuldade de pagar o {produto} e queria renegociar a dívida de R$ {valor}.",
    ],
    "Conta corrente": [
        "Foi cobrada uma {produto} de R$ {valor} em {data} que eu não conhecia.",
        "Não consigo baixar o {produto} do mês pelo aplicativo.",
        "Quero entender por que meu saldo da {produto} ficou negativo em R$ {valor} no dia {data}.",
        "Preciso alterar o pacote de serviços da {produto}; a mensalidade de R$ {valor} está alta.",
    ],
    "PIX": [
        "Fiz um {produto} de R$ {valor} em {data} e o valor não chegou para a outra pessoa.",
        "Não consigo cadastrar minha {produto} no aplicativo, aparece erro.",
        "Enviei um {produto} de R$ {valor} para a pessoa errada em {data}. Como faço para devolver?",
        "O limite noturno do {produto} está muito baixo, preciso de pelo menos R$ {valor}.",
    ],
    "Atendimento": [
        "Esperei mais de uma hora no {produto} em {data} e não fui atendido.",
        "O {produto} está travando desde {data}, não consigo entrar.",
        "Fui muito bem atendido no {produto} em {data}, quero elogiar a equipe.",
        "Liguei três vezes e o {produto} sempre cai antes de resolver meu problema.",
    ],
}
PESO_MOTIVOS = {"Cartão": 0.3, "Crédito": 0.25, "Conta corrente": 0.15, "PIX": 0.18, "Atendimento": 0.12}


def gerar(seed: int, n: int, saida: Path) -> None:
    rng = random.Random(seed)
    with open(COOPERADOS, encoding="utf-8") as f:
        ids = [r["id_cooperado"] for r in csv.DictReader(f) if not r["data_desligamento"]]

    inicio, fim = date(2026, 7, 1), date(2026, 12, 28)
    motivos = list(PESO_MOTIVOS)
    linhas = []
    verdade = {}  # motivo real de cada atendimento (para a amostra rotulada do T3)
    for i in range(1, n + 1):
        motivo = rng.choices(motivos, weights=[PESO_MOTIVOS[m] for m in motivos])[0]
        d = inicio + timedelta(days=rng.randint(0, (fim - inicio).days))
        d_mencionada = d - timedelta(days=rng.randint(0, 20))
        valor = rng.choice([round(rng.uniform(15, 900), 2), float(rng.choice([500, 1000, 2000, 5000, 10000, 15000, 30000]))])
        valor_txt = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        texto = rng.choice(TEMPLATES[motivo]).format(
            produto=rng.choice(PRODUTOS[motivo]), valor=valor_txt, data=d_mencionada.strftime("%d/%m/%Y"))
        # ruído no motivo registrado pelo atendente
        r = rng.random()
        registrado = motivo if r > 0.15 else ("Outros" if r > 0.05 else rng.choice([m for m in motivos if m != motivo]))
        canal = "Ouvidoria" if "contestar" in texto and rng.random() < 0.5 else rng.choices(CANAIS, weights=PESO_CANAIS)[0]
        linhas.append([700000 + i, rng.choice(ids), d.isoformat(), canal, registrado, texto])
        verdade[700000 + i] = motivo

    linhas.sort(key=lambda x: x[2])
    saida.parent.mkdir(parents=True, exist_ok=True)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_atendimento", "id_cooperado", "data_atendimento", "canal", "motivo_registrado", "texto_atendimento"])
        w.writerows(linhas)
    print(f"{len(linhas)} atendimentos em {saida.resolve()}")

    # Amostra rotulada (Treinamento 3, Lab 4): 60 atendimentos com o motivo CORRETO,
    # para medir a qualidade do ai_classify. Usa outro gerador para não alterar o CSV acima.
    amostra = sorted(random.Random(seed + 1).sample(sorted(verdade), 60))
    rot = saida.parent / "atendimentos_rotulados.csv"
    with open(rot, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_atendimento", "motivo_correto"])
        w.writerows([[i, verdade[i]] for i in amostra])
    print(f"60 atendimentos rotulados em {rot.resolve()}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--saida", type=Path, default=AQUI / "dados" / "atendimentos.csv")
    a = ap.parse_args()
    gerar(a.seed, a.n, a.saida)
