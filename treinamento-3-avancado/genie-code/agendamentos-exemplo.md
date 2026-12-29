# Agendamentos no Genie Code: exemplos para quem sustenta o ambiente

Pedidos para transformar em **agendamentos** no Genie Code. Use no treinamento sobre o sandbox; em produção, combine com o time de plataforma quais rotinas e destinatários são permitidos.

## 1. Checagem diária dos meus jobs e pipelines

> Todo dia às 7h, verifique os jobs e pipelines dos quais sou dono que rodaram nas últimas 24 horas. Para cada falha, explique a causa provável a partir do log de erro e sugira a correção. Se tudo rodou bem, responda só "Sem falhas".

## 2. Qualidade de dados de uma tabela

> Toda segunda às 8h, analise a tabela treinamento.ws3_sandbox.base_cooperados_<iniciais> e informe:
> - linhas duplicadas por id_cooperado;
> - percentual de nulos em cada coluna;
> - variação da contagem de linhas e de cooperados ativos em relação à semana anterior (alerte se passar de 5%);
> - valores fora do padrão: data_admissao no futuro, saldo_devedor negativo, max_dias_atraso negativo.
> Mostre só o que estiver fora do padrão.

## 3. Mudanças fora do padrão nas métricas

> Todo dia 2 do mês, compare o % de inadimplência do último fechamento com o do fechamento anterior, por cooperativa, usando a Metric View treinamento.ws3_sandbox.mv_indicadores_<iniciais>. Destaque variações acima de 0,5 ponto percentual.

## Cuidados

- Agendamentos rodam com **as suas permissões** e contam no consumo.
- Resultado agendado é **exploratório**: serve para acompanhar e perceber mudanças.
- **Apague** os agendamentos criados no treinamento ao final da sessão.
