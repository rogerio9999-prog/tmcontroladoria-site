---
titulo: "Como preparar o sistema emissor de notas para a Reforma Tributária: checklist, testes e o que perguntar ao fornecedor"
resumo: A CBS e o IBS passam a ser cobrados em 1º de março de 2027. Veja o checklist do emissor de notas, onde testar em janeiro e fevereiro e as perguntas certas para o fornecedor do sistema.
titulo_seo: "Emissor de notas para 2027: checklist da reforma"
descricao: "Checklist do emissor de notas para a CBS e o IBS: cadastro, onde testar em janeiro e fevereiro de 2027, APIs e as perguntas para o fornecedor."
data: 2026-11-15
atualizado: 2027-01-01
categoria: Reforma Tributária
tags: [NF-e, NFC-e, NFS-e, sistema emissor, checklist, apuração assistida, API, DARF, 2027]
fontes:
  - Receita Federal e Comitê Gestor do IBS, Comunicado Conjunto (24/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs
  - Receita Federal, cronograma dos documentos fiscais eletrônicos | https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/orientacoes-da-reforma-tributaria/cronograma
  - Receita Federal, novas APIs para a apuração da CBS (11/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/liberadas-novas-apis-para-apuracao-de-cbs
  - Receita Federal, ambiente PILOTO da CBS | https://piloto-cbs.tributos.gov.br/
  - Portal da NFS-e de padrão nacional | https://www.gov.br/nfse/pt-br
  - Lei Complementar nº 214/2025, Planalto | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm
checagem:
  - As datas do BETA (reabertura em 04/01/2027 e novo fechamento em meados de fevereiro) vêm do comunicado de 24/12/2026; conferir na página da Receita antes de programar testes
  - Confirmar a situação de Uberaba na NFS-e de padrão nacional antes de citar a cidade de forma específica
  - Os valores dos exemplos são ilustrativos, e os 3 minutos por item são estimativa do escritório
---

Em 1º de março de 2027, o seu emissor de notas precisa estar pronto para um cenário novo. PIS e Cofins saem, a CBS passa a ser cobrada de verdade, o IBS entra com alíquota simbólica, e as notas das empresas do Simples passam a exigir esses campos. Descobrir um problema de sistema com o caixa aberto e o cliente esperando é a pior forma de começar. Janeiro e fevereiro servem para testar.

## Em que pé está cada empresa

- **Lucro Presumido e Lucro Real** já informam CBS e IBS: desde agosto de 2026 nas notas de mercadorias e, nos serviços, em etapas desde outubro. Desde 1º de janeiro, a nota leva as alíquotas reais, de 10,4% de CBS e 0,1% de IBS, antes de reduções. Até 28 de fevereiro é teste, sem pagamento.
- **Simples Nacional sem a opção pelo regime regular** não tem essa obrigação até 28 de fevereiro. Em 1º de março, ela começa.
- **Imposto Seletivo** só entra na nota em 1º de março, para fabricantes e importadores de itens como bebidas, veículos e cigarros. Veja [o que é e quem paga](/blog/imposto-seletivo-o-que-e-quem-paga/).

## Checklist do sistema

**1. Versão do emissor.** O fornecedor já liberou a versão com os campos de CBS e IBS? Se você usa emissor gratuito ou da prefeitura, ele foi atualizado?

**2. Cadastro de produtos e serviços.** Todo item tem NCM ou código de serviço, CST e cClassTrib? Os itens com alíquota zero ou redução estão marcados? Veja [cClassTrib e CST na NF-e](/blog/cclasstrib-cst-nfe-cadastro-produtos/).

**3. Cadastro de clientes.** O sistema sabe se o cliente é do regime regular, do Simples ou consumidor final? O CPF é registrado com facilidade no caixa?

**4. Operações fora do padrão.** Devolução, bonificação, brinde, conserto, consignação e venda a órgão público estão configurados?

**5. Relatórios.** O sistema mostra os débitos de CBS e IBS do período e os créditos das notas de compra, separados por tributo?

**6. Testes.** Já foi emitida uma nota de teste para cada tipo de operação, com os valores conferidos pelo contador?

Quem presta serviço deve confirmar também qual emissor de NFS-e, a nota de serviço, usar no município. Veja [NFS-e no padrão nacional](/blog/nfs-e-padrao-nacional-empresas/).

## O custo de um item mal cadastrado

Uma loja de produtos naturais de Uberaba, fora do Simples, vende R$ 15.000 por mês de um item com direito a 60% de redução, mas ele ficou cadastrado com tributação integral. A conta a partir de março:

| Cadastro | Conta | CBS e IBS no mês |
|---|---|---|
| Errado (integral) | R$ 15.000 × 10,5% | R$ 1.575 |
| Certo (redução de 60%) | R$ 15.000 × 10,5% × 40% | R$ 630 |
| **Diferença** | | **R$ 945** |

Em 12 meses, são R$ 11.340 a mais em um único produto. Para comparar: revisar 400 itens, a 3 minutos cada, leva 20 horas.

## Onde testar em janeiro e fevereiro

| Ambiente da Receita | Situação | Para que serve |
|---|---|---|
| BETA | Reabre em 4/01 e fecha de novo em meados de fevereiro | Ver as notas reais da empresa e a apuração |
| PILOTO | Aberto | Testar com documentos simulados |

Para conferir o cálculo de uma venda antes de emitir, há também o [simulador oficial](/blog/simulador-calculadora-tributos-ibs-cbs-como-testar-antes-de-emitir/).

Trinta vendas iguais ensinam pouco. Peça ao fornecedor do sistema três casos que costumam dar problema:

1. **Venda a outra empresa**, para ver como o crédito do cliente aparece.
2. **Devolução**, para conferir o estorno. Veja [devolução e crédito](/blog/reforma-devolucao-cancelamento-nota-credito-ibs-cbs/).
3. **Bonificação ou retirada do dono**, que a lei trata de forma própria. Veja [brinde, bonificação e retirada](/blog/reforma-brinde-bonificacao-retirada-dono-incide-ibs-cbs/).

Nos dois ambientes dá para simular o pagamento de duas formas: **PCONT**, em que a empresa paga o que deve, e **RAD**, em que o comprador recolhe o tributo da compra. A Receita recomenda o RAD a partir de março para quem vai usar crédito das compras, enquanto os bancos não oferecem o [split payment](/blog/split-payment-como-vai-funcionar/).

## As APIs: o sistema conversando com a Receita

O fornecedor pode dizer que "está integrando as APIs da CBS". API é o canal que liga um sistema a outro, sem ninguém digitar. As da Receita permitem consultar débitos, créditos e pagamentos e emitir o DARF das duas formas, PCONT e RAD.

Um exemplo com números fictícios: uma distribuidora no Lucro Presumido tem R$ 6.000 de CBS sobre as vendas e R$ 4.200 de crédito das compras. Paga 6.000 - 4.200 = **R$ 1.800**. Com o sistema integrado, ela compara essa conta com a da Receita antes do vencimento. Se uma compra não gerou crédito por erro do fornecedor, a diferença aparece no fechamento, e não meses depois. Sobre o que gera crédito, veja [crédito de IBS e CBS](/blog/credito-amplo-ibs-cbs-o-que-gera-credito/).

Quem está no Simples e paga tudo no DAS não apura a CBS por fora e não precisa dessa integração agora.

## Cinco perguntas para o fornecedor

1. Em que data a versão para 1º de março será instalada, e há custo?
2. O sistema vai usar as APIs da Receita? Só para consultar ou também para emitir o DARF?
3. Os testes de vocês rodam no BETA, no PILOTO ou nos dois?
4. Quando o leiaute da nota muda, como vocês avisam e em quanto tempo atualizam?
5. Quem da minha equipe poderá gerar guias, e como fica esse controle?

## Quem faz o quê

| Tarefa | Responsável |
|---|---|
| Atualizar a versão e testar a integração | Fornecedor do sistema |
| Revisar NCM, CST e cClassTrib | Empresa, com o contador |
| Conferir valores e relatórios | Contador |
| Treinar caixa e faturamento | Empresa |

## O que fazer agora

1. Mande as cinco perguntas ao fornecedor e peça a resposta por escrito.
2. Comece a revisão do cadastro pelos itens de maior faturamento.
3. Marque os testes para janeiro, antes do novo fechamento do BETA.
4. Treine quem emite nota, principalmente nas operações fora do padrão.
5. Siga o [roteiro de janeiro e fevereiro](/blog/reforma-janeiro-e-fevereiro-de-2027-como-usar-os-dois-meses-extras-de-teste/) para compras, preços, contratos e caixa.
