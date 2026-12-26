---
titulo: "Reforma na prática: como usar os dois meses extras de teste (janeiro e fevereiro de 2027) antes de a CBS e o IBS valerem"
resumo: Com a cobrança adiada para 1º/03/2027, janeiro e fevereiro viram ensaio geral. Veja o que testar em notas, cadastro e apuração, com exemplo numérico e o que ainda depende de ajuste das normas.
titulo_seo: "CBS e IBS: como usar os dois meses extras de teste"
data: 2026-12-25
categoria: Reforma Tributária
tags: [reforma tributária, CBS, IBS, teste, ambiente piloto, apuração assistida, nota fiscal, 2027]
fontes:
  - Receita Federal, Comunicado Conjunto RFB e CGIBS (24/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs
  - Receita Federal, Cronograma da Reforma Tributária do Consumo | https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/orientacoes-da-reforma-tributaria/cronograma
  - Ambiente PILOTO da CBS | https://piloto-cbs.tributos.gov.br/
checagem:
  - Os ajustes às normas já publicadas (inclusive a IN sobre crédito de PIS/Cofins) ainda seriam feitos "nos próximos dias" segundo o comunicado de 24/12; conferir o texto final antes de planejar o uso do crédito
  - Confirmar a data de reabertura do BETA (04/01/2027) e da pausa do PILOTO na virada do ano, pois podem mudar
  - O exemplo numérico usa as alíquotas citadas no comunicado (CBS 10,4% e IBS 0,1%) sem redutores; cada produto ou serviço pode ter redutor diferente (cClassTrib)
---

Quando a cobrança estava marcada para janeiro, o susto era o relógio. Agora a pergunta é outra: o que fazer com **dois meses de ensaio** sem que o ensaio vire desculpa para deixar tudo para fevereiro? O comunicado da Receita e do Comitê Gestor do IBS de 24/12 fixou o início "definitivo e improrrogável" de CBS, IBS e Imposto Seletivo em **1º de março de 2027**. Este post é um roteiro de trabalho para esse intervalo. A notícia em si está em [CBS e IBS só começam a ser cobrados em 1º de março](/blog/cbs-e-ibs-so-comecam-a-ser-cobrados-em-1-de-marco-de-2027-comunicado-receita-cgibs/).

## O que muda no calendário e o que não muda

- Até 28/02/2027: PIS/Cofins, IPI e IOF-Seguros seguem exatamente como hoje, com as mesmas escriturações.
- O destaque de CBS e IBS nas notas continua no cronograma, como **teste**, sem recolhimento.
- Quem erra o destaque não é responsabilizado no período de transição, desde que cumpra os requisitos do Programa de Conformidade, prorrogado até 28/02/2027.
- ICMS e ISS não mudam.

## Semana 1 (de 4 a 8 de janeiro): olhar as notas que saem

Em 04/01/2027 o ambiente BETA reabre para consulta e testes. O ambiente PILOTO já está aberto e processa documentos simulados. O primeiro passo é conferir se as notas emitidas pelo seu sistema chegam com CBS e IBS preenchidos.

Exemplo, com a mesma lógica do comunicado e sem redutores: uma venda de R$ 8.000,00 de produto com alíquota cheia teria CBS de R$ 832,00 (10,4%) e IBS de R$ 8,00 (0,1%), somando R$ 840,00 de tributo destacado, que no teste não é pago. Se a sua nota mostra outro número, o primeiro suspeito é o cadastro do produto (classificação), e não a alíquota. A conferência do cadastro está em [cClassTrib e CST no cadastro de produtos](/blog/cclasstrib-cst-nfe-cadastro-produtos/).

## Semana 2 e 3: cadastro, clientes e fornecedores

- Confira se o CNPJ Técnico (para quem precisa) está regularizado. A Receita disse que manterá os sistemas abertos até 28/02/2027, mas pediu para não deixar para a última hora.
- Revise os cadastros de clientes e fornecedores com CNPJ, regime e endereço corretos. Erro de cadastro vira rejeição de nota.
- Peça ao fornecedor do sistema um teste de pagamento nas modalidades PCONT (pagamento pelo contribuinte) e RAD (recolhimento pelo adquirente), que os ambientes BETA e PILOTO permitem simular.

## Semana 4 a 6: apuração e caixa

O módulo de apuração assistida pode ser testado nos dois ambientes. O protótipo do módulo de ajuste simplificado sai no início de janeiro, e o módulo definitivo, para a competência de março, a partir de 16/04/2027.

Aqui entra a dúvida mais delicada: o crédito de PIS/Cofins apurado em janeiro e fevereiro de 2027 poderá ser usado no cálculo da CBS devida a partir de março, segundo o comunicado. Porém, a Receita disse que a instrução normativa correspondente será ajustada, e a regra operacional (como e em que ritmo o crédito entra) ainda não foi publicada. **Não faça previsão de caixa que dependa do detalhe antes de ver o texto final.**

Empresas que já tinham calculado o impacto em preço e margem podem aproveitar o intervalo para refazer a simulação. Para isso, veja [simulação de margem em três cenários](/blog/reforma-simulacao-margem-2027-tres-cenarios/).

## O que o Simples puro pode fazer

Quem está no Simples sem ter optado pelo regime regular de CBS e IBS não tem obrigação de destacar esses tributos nas notas até 28/02/2027. O que vale para essa empresa é conferir **se a opção feita em dezembro ficou como pretendida**, o que está em [conferir sua opção: Simples puro ou híbrido](/blog/reforma-prazo-de-20-12-passou-como-conferir-sua-opcao-simples-puro-ou-hibrido/), e se os clientes empresariais já perguntaram sobre crédito.

## Armadilha comum: tratar o teste como "ainda não vale"

O Programa de Conformidade protege de responsabilização, mas **pede aumento contínuo e progressivo da emissão com o destaque correto**. Deixar para emitir tudo certo só em março vai contra a regra de proteção.

## O que fazer agora

1. Peça ao fornecedor do sistema a confirmação de que as notas de janeiro saem com CBS e IBS no leiaute do cronograma.
2. Marque 04/01 (reabertura do BETA) e 28/02 (fim do período de teste) na agenda.
3. Escolha duas rotas de nota para testar todo dia útil: uma venda B2B e uma para consumidor final.
4. Revise contratos e orçamentos que citavam janeiro como data de início.
5. Converse com o contador antes de qualquer mudança de preço baseada nos números de teste.
