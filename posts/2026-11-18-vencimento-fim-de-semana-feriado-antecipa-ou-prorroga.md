---
titulo: "Vencimento em fim de semana ou feriado: o que é antecipado e o que é prorrogado"
resumo: DAS, INSS, FGTS, DCTFWeb e EFD-Reinf reagem de forma diferente a sábados, domingos e feriados. Veja a regra de cada um e os meses de 2027 em que ela muda a data do pagamento.
titulo_seo: "Vencimento no fim de semana: antecipa ou prorroga?"
data: 2026-11-18
atualizado: 2027-01-01
categoria: Prazos e Agenda
tags: [prazos, agenda fiscal, DAS, FGTS, DCTFWeb, EFD-Reinf, dia útil]
fontes:
  - Receita Federal, Agenda Tributária | https://www.gov.br/receitafederal/pt-br/assuntos/agenda-tributaria
  - Simples Nacional, Perguntas e Respostas (pergunta 6.8) | https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/PerguntaoSN.pdf
  - Lei nº 8.212/1991, art. 30 (INSS da folha), Planalto | https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm
  - FGTS Digital, perguntas frequentes | https://www.gov.br/trabalho-e-emprego/pt-br/servicos/empregador/fgtsdigital/perguntas-frequentes
  - Lei nº 9.430/1996, art. 61 (multa de mora), Planalto | https://www.planalto.gov.br/ccivil_03/leis/l9430.htm
  - Lei nº 662/1949 (feriados nacionais), Planalto | https://www.planalto.gov.br/ccivil_03/leis/l0662.htm
checagem:
  - Dias da semana de 2027 conferidos com Python; regras conferidas em 01/01/2027 na Lei nº 8.212, no Perguntas e Respostas do Simples, no FGTS Digital e na Agenda Tributária
  - IRRF da folha no último dia útil até o dia 20 (Lei nº 11.196/2005, art. 70) e PIS e Cofins no dia 25 com antecipação, citados como regra geral; conferir na Agenda do mês
  - Feriados municipais de Uberaba não foram considerados
---

Todo ano alguém paga o FGTS na segunda-feira porque "o dia 20 caiu no domingo" e descobre que a guia estava atrasada. Ou antecipa o DAS sem necessidade. **Cada tributo tem a sua própria regra para o dia sem expediente bancário**, e misturar as regras é a causa mais comum de multa evitável.

## As duas regras: antecipa ou prorroga

Quando o vencimento cai em sábado, domingo ou feriado, existem dois caminhos:

- **Antecipação:** você paga no dia útil anterior. É o que vale para o INSS da folha, o IRRF e o FGTS.
- **Prorrogação:** você paga no dia útil seguinte. É o caso do DAS do Simples Nacional e do DAS-MEI.

A regra de cada obrigação está na norma própria dela. Não existe um "padrão do mês".

## Quadro de referência

| Obrigação | Vencimento-base | Se não for dia útil |
|---|---|---|
| DAS (Simples Nacional) e DAS-MEI | dia 20 | Dia útil seguinte |
| INSS da folha e IRRF (DARF da DCTFWeb) | dia 20 | Dia útil anterior |
| FGTS Digital | dia 20 | Dia útil anterior |
| Folha no eSocial e EFD-Reinf | dia 15 | Dia útil seguinte |
| PIS e Cofins (Presumido e Real), até a apuração de fevereiro de 2027 | dia 25 | Dia útil anterior |
| DCTFWeb e carnê-leão | último dia útil do mês seguinte | Já é dia útil por definição |

Os detalhes de cada declaração estão em [DCTFWeb: o que é e qual o prazo](/blog/dctfweb-o-que-e-prazo/) e [EFD-Reinf: o que é e qual o prazo](/blog/efd-reinf-o-que-e-quem-entrega/).

## Os meses de 2027 em que a data muda

O dia 20 cai em dia sem expediente bancário quatro vezes em 2027. Nesses meses, a folha e o DAS se separam:

| Dia 20 | INSS, IRRF e FGTS | DAS e DAS-MEI |
|---|---|---|
| sábado, 20/02 | sexta, 19/02 | segunda, 22/02 |
| sábado, 20/03 | sexta, 19/03 | segunda, 22/03 |
| domingo, 20/06 | sexta, 18/06 | segunda, 21/06 |
| sábado, 20/11 | sexta, 19/11 | segunda, 22/11 |

O dia 15, do eSocial e da EFD-Reinf, cai em sábado em maio, em domingo em agosto e em feriado em novembro. A entrega passa para segunda, 17/05, segunda, 16/08, e terça, 16/11.

A lista completa, mês a mês, está no [calendário de obrigações](/blog/calendario-de-obrigacoes/).

## Exemplo: quanto custa errar a direção

Imagine uma empresa do Simples em Uberaba com DAS de R$ 3.000 e INSS da folha de R$ 900, em um mês em que o dia 20 é sábado.

- Se o responsável paga **tudo na sexta, dia 19**, não há multa. O DAS só saiu do caixa antes do necessário.
- Se paga **tudo na segunda, dia 22**, o DAS está em dia, mas o INSS está três dias atrasado. A multa é de 0,33% por dia: 3 x 0,33% = 0,99%, ou R$ 8,91, mais juros.

O valor do exemplo é pequeno, mas o atraso aparece na situação fiscal da empresa e pode travar uma certidão. Antecipar demais custa caixa. Atrasar custa multa.

## Cuidados práticos

- **Agendamento bancário não é pagamento.** Em dia sem expediente, o agendamento só é efetivado no dia útil seguinte. Para tributo antecipado, isso significa atraso.
- **Feriado local conta.** Feriado municipal ou estadual pode alterar o "dia útil" bancário na sua praça. Confira o calendário de Uberaba.
- **A agenda oficial manda.** A Receita publica a agenda tributária de cada mês. Quando ela divergir deste texto, vale a oficial. Veja [como confirmar um vencimento](/blog/guia-definitivo-como-confirmar-vencimento-certo-agenda-tributaria/).

## O que fazer agora

1. **Marque na agenda** os meses em que o dia 20 não é dia útil: fevereiro, março, junho e novembro de 2027.
2. **Crie dois lembretes nesses meses:** um para a folha, na sexta, e outro para o DAS, na segunda.
3. **Pague um dia antes** sempre que o caixa permitir.
4. Na dúvida sobre uma obrigação específica, pergunte ao seu contador antes do dia.
