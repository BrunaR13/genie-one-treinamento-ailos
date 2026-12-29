# Gera versao-dados-reais/deck/index.html a partir do deck/index.html (v1).
# Uso: python3 ferramentas/gerar_deck_v2.py deck/index.html versao-dados-reais/deck/index.html
# ATENÇÃO: sobrescreve o deck v2. Se o deck v2 já foi editado à mão, NÃO rode;
# edite o v2 direto. Cada substituição exige o texto exato do v1 (assert).

import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
P = lambda t: f'<span class="pendente">{t}</span>'
AG_COOP = P('[Genie Agent de Cooperados]')
AG_CRED = P('[Genie Agent de Crédito]')
COOP = P('[Cooperativa X]')
reps = [
# título
('<title>Genie One para Usuários de Negócio · Ailos</title>', '<title>Genie One para Usuários de Negócio · Ailos · dados reais</title>'),
# agenda
('<td>Hands-on guiado: 4 missões com dados fictícios</td>', '<td>Hands-on guiado: 4 missões nos Genie Agents da Ailos</td>'),
('<td>Exploração livre nos seus dados</td>', '<td>Exploração livre: perguntas do seu dia a dia</td>'),
# slide 7 permissões: nota
('Se fizer sentido, mencionar que dados sensíveis aparecem mascarados para quem não tem permissão.',
 'Com dados reais isso vai acontecer de verdade na turma: colegas de cooperativas diferentes vão ver números diferentes. Antecipar aqui evita a desconfiança. Dados sensíveis aparecem mascarados para quem não tem permissão.'),
# slide 8 demo
('<li><p>Abra o Genie Agent <b>Cooperados (Treinamento)</b>. Compare: perguntar no chat geral × direto no agent.</p></li>',
 f'<li><p>Abra o {AG_COOP}. Compare: perguntar no chat geral × direto no agent.</p></li>'),
('Gabarito com os dados fictícios: 10.424 ativos no total; ver instrutor/gabarito.md.',
 'Usar o número registrado no gabarito da turma (instrutor/gabarito-modelo.md), conferido na véspera com um usuário Consumer. Lembrar que o número projetado é o do <b>seu</b> perfil de acesso.'),
# slide 11 exemplo
('<p class="small" style="margin-bottom:8px">Exemplo com os dados do treinamento</p>\n    <p>"Qual o percentual de inadimplentes?" pode virar <b>1,4%</b> (sobre todos os cooperados ativos) ou <b>4,0%</b> (sobre quem tem crédito). Os dois estão "certos"; a pergunta é que estava incompleta.</p>',
 '<p class="small" style="margin-bottom:8px">Exemplo</p>\n    <p>"Qual o percentual de inadimplentes?" pode ser calculado <b>sobre todos os cooperados ativos</b> ou <b>só sobre quem tem crédito</b>, com atraso acima de 15 ou de 90 dias. Todos os números estão "certos"; a pergunta é que estava incompleta.</p>'),
('Esse exemplo será refeito na Missão 2. Não entregar ainda a definição oficial; deixar a curiosidade.',
 'Esse exemplo será refeito na Missão 2 com os dados reais. Se já tiver os números do gabarito da turma, pode citá-los aqui.'),
# fórmula exemplo
('<tr><td>Onde</td><td>Qual cooperativa, posto ou região?</td><td>Cooperativa Vale Verde</td></tr>',
 f'<tr><td>Onde</td><td>Qual cooperativa, posto ou região?</td><td>{COOP}</td></tr>'),
('"Quantos cooperados pessoa física foram admitidos na Cooperativa Vale Verde entre 01/08/2026 e 31/12/2026? Mostre por mês em gráfico de barras."',
 '"Quantos cooperados pessoa física foram admitidos na [Cooperativa X] entre 01/08/2026 e 31/12/2026? Mostre por mês em gráfico de barras."'),
# antes e depois
('<td>Quantos cooperados foram admitidos entre 01/08/2026 e 31/12/2026 na Cooperativa Vale Verde? Mostre por mês.</td>',
 f'<td>Quantos cooperados foram admitidos entre 01/08/2026 e 31/12/2026 na {COOP}? Mostre por mês.</td>'),
('<td>Qual o percentual de cooperados inadimplentes na Cooperativa Vale Verde no fechamento de 30/11/2026? Qual definição de inadimplente você usou?</td>',
 f'<td>Qual o percentual de cooperados inadimplentes na {COOP} no último fechamento mensal? Qual definição de inadimplente você usou?</td>'),
# intervalo
('<p class="sub">Na volta: hands-on. Deixe o Genie Agent <b>Cooperados (Treinamento)</b> aberto.</p>',
 f'<p class="sub">Na volta: hands-on. Deixe o {AG_COOP} aberto.</p>'),
# hands-on intro
('<p style="margin-bottom:16px">Use o roteiro impresso ou o link do material. Dados <b>fictícios</b>: nenhuma informação real de cooperado.</p>',
 '<p style="margin-bottom:16px">Use o roteiro impresso ou o link do material. São os <b>dados reais</b> da Ailos: siga os cuidados do slide anterior.</p>'),
('Gabarito em instrutor/gabarito.md. Se alguém terminar antes, sugerir as perguntas extras do banco de perguntas.',
 'Gabarito da turma em instrutor/gabarito-modelo.md, preenchido na véspera. Os números podem variar entre participantes por permissão e por atualização dos dados. Se alguém terminar antes, sugerir as perguntas extras do banco de perguntas.'),
# missão 1
('<div class="q good">Quantos cooperados foram admitidos entre agosto e dezembro de 2026 na Cooperativa Vale Verde?</div>',
 f'<div class="q good">Quantos cooperados foram admitidos entre agosto e dezembro de 2026 na {COOP}?</div>'),
('Gabarito: 218 admitidos (64 ago, 45 set, 42 out, 20 nov, 47 dez). 203 continuam ativos. Se alguém obtiver 203, discutir: o Genie excluiu desligados. Ninguém errou, as premissas são diferentes.',
 'Onde: ' + AG_COOP + '. Gabarito: ver gabarito-modelo.md. Variações esperadas: excluir desligados depois da admissão; contar só PF; participantes de outra cooperativa que não enxergam a [Cooperativa X] (nesse caso, peça que usem a própria cooperativa). Ninguém errou, as premissas são diferentes.'),
# missão 2
('Gabarito (fechamento 30/11/2026, atraso &gt; 90 dias): 146 cooperados; 1,40% sobre os ativos ou 4,04% sobre os tomadores de crédito. Com atraso &gt; 15 dias: 5,05% / 14,52%. Por saldo: 2,99% da carteira. "Atualmente" = último fechamento disponível (30/11), não hoje. Definição oficial da Ailos: <span class="pendente">a confirmar</span>.',
 'Onde: ' + AG_CRED + '. Gabarito: ver gabarito-modelo.md (percentual sobre ativos, sobre tomadores e por saldo). "Atualmente" = último fechamento disponível, que provavelmente não é hoje. Comparar com a definição oficial da Ailos, que deve estar nas instruções do agent.'),
# missão 3
('Gabarito (90 dias até 28/12/2026, último dia com dados): 383 admitidos, 162 com cartão em situação Ativo (42,3%). Se "ativo" exigir transação nos últimos 90 dias: 141 (36,8%). Se o Genie contar a partir de hoje, o número muda um pouco: ótimo gancho para a conferência.',
 'Esta missão cruza cadastro e cartões. Rodar no Genie Agent que tiver as duas coisas; se nenhum tiver, usar o chat geral do Genie One e mostrar quais fontes ele citou. Gabarito: gabarito-modelo.md. Conferir se os 90 dias foram contados a partir de hoje ou da última data com dados.'),
# missão 4
('Gabarito: de 9.422 (jan/26) para 10.424 (dez/26, até dia 28), cerca de +10,6%. O crescimento desacelera em nov/dez. Boa hipótese para levar ao analista: "a desaceleração de novembro é sazonal ou está ligada a mais desligamentos?". Isso conecta com o Bloco 7.',
 'Onde: ' + AG_COOP + '. Gabarito: gabarito-modelo.md. Com dados reais, a tendência pode ser qualquer uma: o importante é a turma formular a pergunta para o analista. Isso conecta com o Bloco 7.'),
# skill
('<div class="q" style="margin-top:16px;font-size:18px">/explorar-cooperados Quantos cooperados foram admitidos em novembro de 2026 na Cooperativa Vale Verde?</div>',
 '<div class="q" style="margin-top:16px;font-size:18px">/explorar-cooperados Quantos cooperados foram admitidos em novembro de 2026 na <span class="pendente">[Cooperativa X]</span>?</div>'),
# agendamento
('cooperados foram admitidos na semana anterior na Cooperativa Vale Verde, comparando',
 'cooperados foram admitidos na semana anterior na <span class="pendente">[Cooperativa X]</span>, comparando'),
# exploração livre
('<li><p>Faça 2 ou 3 perguntas do seu dia a dia, sobre os dados a que você já tem acesso.</p></li>',
 '<li><p>Faça 2 ou 3 perguntas do seu dia a dia, no Genie Agent do seu assunto ou no chat geral.</p></li>'),
('<p class="small" style="margin-top:24px">Dados disponíveis para esta turma: <span class="pendente">[confirmar com a governança]</span></p>',
 '<p class="small" style="margin-top:24px">Genie Agents disponíveis para esta turma: <span class="pendente">[lista de agents]</span></p>'),
('<p class="sub" style="margin-top:30px">Modelo de registro: <b>templates/registro-de-hipotese.md</b> no material de apoio.</p>',
 '<p class="sub" style="margin-top:30px">Modelo de registro: <b>versao-dados-reais/templates/registro-de-hipotese.md</b> no material de apoio.</p>'),
]
for a, b in reps:
    assert s.count(a) == 1, ('não encontrado/duplicado', a[:80], s.count(a))
    s = s.replace(a, b)

# slide novo: cuidados com dados reais, inserido antes do slide 9 (seção Bloco 3)
novo = f'''<!-- 8b. Cuidados com dados reais -->
<section class="slide">
  <div class="eyebrow">Bloco 2 · dados reais</div>
  <h2>Hoje vamos usar <span class="accent">dados reais</span></h2>
  <div class="grid2">
    <div class="card">
      <h3>Onde vamos perguntar</h3>
      <ul class="b">
        <li><p>{AG_COOP}</p></li>
        <li><p>{AG_CRED}</p></li>
        <li><p>{P('[outros agents da turma]')}</p></li>
      </ul>
    </div>
    <div class="card bad">
      <span class="tag bad">Cuidados</span>
      <ul class="b">
        <li><p>Prefira perguntas <b>agregadas</b> (quantos, quanto, percentual). Evite listar cooperados.</p></li>
        <li><p>Não copie, fotografe ou compartilhe resultados fora do ambiente.</p></li>
        <li><p>Seu número pode ser diferente do colega: <b>permissões diferentes</b>.</p></li>
        <li><p>Os dados se atualizam: o número de hoje pode mudar amanhã.</p></li>
      </ul>
    </div>
  </div>
  <aside class="notes">Slide exclusivo da versão com dados reais. Ler os cuidados com calma: a turma vai trabalhar com informação de cooperados. Se a Ailos tiver uma política de uso de dados (LGPD, classificação da informação), citar aqui: {P('[política da Ailos]')}. Na demo projetada, faça apenas perguntas agregadas.</aside>
</section>

<!-- 9. Seção: como responde -->'''
a = '<!-- 9. Seção: como responde -->'
assert s.count(a) == 1
s = s.replace(a, novo)
s = s.replace('Genie One · Treinamento usuários de negócio · Ailos</span>', 'Genie One · Treinamento usuários de negócio · Ailos · dados reais</span>')
assert 'Vale Verde' not in s and 'fictíci' not in s.replace('não use os números', ''), [l for l in s.splitlines() if 'Vale Verde' in l or 'fictíci' in l]
open(dst, 'w', encoding='utf-8').write(s)
print('ok')
