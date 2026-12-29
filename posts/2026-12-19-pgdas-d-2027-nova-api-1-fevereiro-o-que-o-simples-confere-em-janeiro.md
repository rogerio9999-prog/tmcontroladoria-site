---
titulo: "PGDAS-D 2027: a nova API só chega em 1º de fevereiro. O que a empresa do Simples confere em janeiro"
resumo: A Receita publicou a documentação da nova API do PGDAS-D, ligada à reforma tributária. Ela começa a valer em 1º/02/2027 para a declaração de janeiro. Veja o que isso muda para quem usa sistema e o que perguntar ao contador.
titulo_seo: "PGDAS-D 2027: o que conferir no Simples em janeiro"
data: 2026-12-19
aviso: cbs-marco
categoria: Reforma Tributária
tags: [PGDAS-D, Simples Nacional, API, reforma tributária, 2027, classificação de atividades, software]
fontes:
  - Receita Federal, Receita Federal divulga documentação da nova API do PGDAS-D (15/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/receita-federal-divulga-documentacao-da-nova-api-do-pgdas-d
  - Receita Federal, Simples Nacional 2027: prazo para conferir e informar receitas anteriores termina em 20 de dezembro (16/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/simples-nacional-2027-prazo-para-conferir-e-informar-receitas-anteriores-termina-em-20-de-dezembro
checagem:
  - A data de 1º de fevereiro de 2027 e o uso da API para a declaração de janeiro de 2027 vêm da notícia da Receita de 15/12/2026. A notícia não detalha endpoints, certificado digital ou procuração
  - A notícia cita uma nova classificação de atividades no PGDAS-D por causa da reforma, mas não explica como ela funciona. O texto não descreve a classificação. Confirmar com o contador e com a documentação de apoio no Portal do Simples Nacional, que não foi possível abrir
  - Confirmar se a declaração de janeiro de 2027 pode ser feita também pelo aplicativo do Portal, sem sistema próprio. A notícia trata só da API
  - Confirmar a data do DAS de janeiro de 2027 na Agenda Tributária, pois o texto não cita o vencimento
---

Sua empresa é do Simples Nacional e o contador (ou o sistema da empresa) gera o DAS todo mês? Então vale saber que o programa que calcula o imposto, o **PGDAS-D** (Programa Gerador do Documento de Arrecadação do Simples Nacional), muda por causa da reforma tributária. E a mudança tem data: **1º de fevereiro de 2027**.

## O que a Receita anunciou

Em 15 de dezembro, a Receita Federal publicou a documentação técnica da **nova API do PGDAS-D**. API é o "conector" que permite a um sistema de gestão ou de contabilidade conversar direto com o programa da Receita, sem digitar tudo à mão.

Pelo que a Receita informa:

- a API fica disponível **a partir de 1º de fevereiro de 2027**;
- ela será usada para entregar a declaração do período de apuração de **janeiro de 2027**;
- o objetivo é ajudar desenvolvedores a adaptar seus sistemas às mudanças da reforma;
- também há um material de apoio, o "PGDAS-D 2027", para facilitar a transição para a **nova classificação de atividades** adotada pelo programa.

Ou seja: a declaração de janeiro, que será feita em fevereiro, já usa o novo desenho.

## O que isso muda para o dono da empresa

Para quem só recebe o DAS pronto do contador, quase nada muda no dia a dia. O trabalho recai sobre o escritório e sobre o fornecedor do sistema. Mas há três pontos em que a sua participação conta:

1. **Cadastro de produtos e serviços.** Se a classificação de atividades muda, o sistema precisa saber a qual atividade cada venda pertence. Cadastro bagunçado gera declaração errada.
2. **Receitas separadas.** Quem vende mercadoria e presta serviço na mesma empresa precisa separar as receitas, como já ocorre hoje. Com o novo programa, vale conferir com o contador se isso continua igual.
3. **Datas.** Se o sistema do seu contador não estiver pronto em 1º de fevereiro, o atraso na declaração é problema seu também.

## Um exemplo simples

Uma loja de Uberaba vende roupa e faz ajuste de barra. Em janeiro de 2027, ela fatura R$ 40.000 com venda de roupas e R$ 3.000 com ajustes. Hoje o contador lança as duas receitas em atividades diferentes. Se o sistema da loja emitir as notas já com o cadastro correto, a declaração de janeiro, em fevereiro, sai sem retrabalho. Se tudo foi cadastrado como "venda de mercadoria", alguém terá de corrigir nota por nota. Os valores são fictícios.

## Antes da virada: dois prazos que não dependem da API

A Receita lembra, em notícia de 16 de dezembro, que quem **entra no Simples em janeiro de 2027** deve conferir e informar suas receitas anteriores até **20 de dezembro** (domingo). Também até 20/12 vai o prazo para cancelar opções pelo Simples e pelo regime regular do IBS e da CBS, conforme a Receita. Veja a conferência no post sobre o [módulo de receitas anteriores do PGDAS-D](/blog/modulo-receitas-anteriores-pgdas-d-confira-ate-20-dezembro/).

## O que fazer agora

1. Pergunte ao contador: "O nosso sistema estará pronto para o PGDAS-D de 1º de fevereiro?"
2. Peça para revisar o cadastro de produtos e serviços em janeiro, junto com a [preparação do sistema emissor de notas](/blog/preparar-sistema-emissor-nota-2027-reforma/).
3. Separe, mês a mês, as receitas de venda e as de serviço.
4. Guarde as notas de janeiro organizadas para a declaração que sai em fevereiro.
5. Não precisa instalar nada: a API é para quem desenvolve ou mantém o sistema, não para o dono da empresa.
