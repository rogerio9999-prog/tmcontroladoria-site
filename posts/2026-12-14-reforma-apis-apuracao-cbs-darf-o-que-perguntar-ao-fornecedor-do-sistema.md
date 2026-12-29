---
titulo: "Receita libera novas APIs da apuração de CBS: o que perguntar ao fornecedor do seu sistema antes de janeiro"
resumo: A Receita liberou consultas de débitos, créditos e pagamentos da CBS e a emissão de DARF por API. Veja o que isso significa para quem não programa e as perguntas certas para o fornecedor do ERP.
titulo_seo: "APIs da CBS: o que perguntar ao fornecedor do sistema"
data: 2026-12-14
aviso: cbs-marco
categoria: Reforma Tributária
tags: [reforma tributária, CBS, apuração assistida, API, DARF, ERP, 2027]
fontes:
  - Receita Federal, Liberadas novas APIs para Apuração de CBS (11/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/liberadas-novas-apis-para-apuracao-de-cbs
  - Receita Federal, Ambiente Beta da CBS será fechado a partir de 14 de dezembro para preparar entrada em produção (11/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/reforma-tributaria-do-consumo-ambiente-beta-da-cbs-sera-fechado-a-partir-de-14-de-dezembro-para-preparar-entrada-em-producao
checagem:
  - A notícia não informa quando as APIs entram em produção para o público geral nem o credenciamento exigido; confirmar na documentação técnica da Receita
  - Confirmar quais empresas usarão a apuração assistida (o texto parte do regime regular de CBS; empresas do Simples no DAS não apuram a CBS por fora)
  - A notícia cita mudança no leiaute de entrada de dados do DARF sem detalhar os campos; o texto não depende deles
  - Os números do exemplo são fictícios e usam uma CBS genérica, sem alíquota
---

O fornecedor do seu sistema de gestão mandou um e-mail dizendo que "já está integrando as APIs da CBS". Você entendeu metade. A boa notícia: não precisa programar nada. Precisa saber o que perguntar.

## O que a Receita liberou

Em 11 de dezembro de 2026, a Receita Federal informou que estão disponíveis novas soluções para a **apuração assistida da CBS**. A página oficial lista funções que um software pode chamar por **API** (um canal que permite a um sistema conversar com outro, sem ninguém digitar):

- consulta de **débitos**;
- consulta de **créditos**;
- consulta de **pagamentos**;
- consulta de **recolhimentos como adquirente**;
- **emissão de DARF** para pagamento como contribuinte (identificada como PCONT);
- **emissão de DARF** para recolhimento como adquirente (identificada como RAD).

As duas últimas são novas. A Receita diz que as soluções funcionam com dados dos ambientes de produção restrita e de produção beta, que a documentação foi atualizada e que mudou o leiaute de entrada dos dados para gerar os DARFs. O texto é dirigido a desenvolvedores de software.

## O que isso muda para o dono da empresa

Na prática, o sistema que você já usa poderá trazer da Receita o quanto a empresa deve de CBS, quanto tem de crédito e o que já pagou, e gerar a guia de pagamento sem você abrir outro site. Se o fornecedor não integrar, o trabalho continua manual e passa para o seu contador.

Quem está no Simples e paga tudo no DAS, em regra, não apura a CBS por fora. Isso muda se a empresa optar pelo regime regular de IBS e CBS (veja [continuar no DAS ou recolher IBS e CBS por fora?](/blog/simples-nacional-ibs-cbs-regime-regular/)). Empresas do Presumido e do Real estarão no regime regular.

## Exemplo ilustrativo

Uma distribuidora de materiais de construção em Uberaba, no Presumido, fecha o mês com os seguintes números fictícios de CBS:

| Item | Valor |
|---|---|
| CBS sobre as vendas (débito) | R$ 6.000 |
| CBS das compras que geram crédito | R$ 4.200 |
| CBS a recolher | R$ 1.800 |

A conta é 6.000 - 4.200 = **R$ 1.800**. Se o ERP consulta débitos e créditos pela API e confere com o que a Receita registrou, a diferença aparece antes do vencimento. Se a nota de uma compra não gerou crédito por erro de cadastro do fornecedor, o problema surge no fechamento, não seis meses depois. Sobre o que gera crédito, leia [o que dá direito a crédito de IBS e CBS](/blog/credito-amplo-ibs-cbs-o-que-gera-credito/).

## Cinco perguntas para o fornecedor do sistema

1. O sistema vai usar as APIs de apuração da CBS? Em que data estará disponível para meus clientes?
2. Ele emite o DARF de recolhimento e o da retenção como adquirente, ou só consulta?
3. Se a Receita mudar o leiaute (e ela já mudou o do DARF), como vocês avisam e atualizam?
4. Quem da minha equipe terá acesso, e como fica o controle de quem gera e paga guias?
5. Existe ambiente de teste em que eu e meu contador possamos simular a apuração com dados reais de dezembro?

## Onde isso se encaixa

O ambiente Beta da CBS fecha a partir de 14 de dezembro para preparar a produção, como explicado em [onde testar até janeiro](/blog/reforma-beta-cbs-fecha-14-dezembro-onde-testar-ate-janeiro/). Para a parte de emissão de nota, veja também [como se preparar o sistema emissor](/blog/preparar-sistema-emissor-nota-2027-reforma/).

## O que fazer agora

- Peça ao fornecedor, por escrito, respostas às cinco perguntas acima.
- Combine com o contador quem confere a apuração mensal da CBS: o sistema, o escritório ou os dois.
- Anote no calendário a data em que o fornecedor prometeu entregar a atualização, e cobre um teste antes de janeiro.
- Se sua empresa está no Simples, confirme com o contador se continuará no DAS. Se sim, o assunto é acompanhamento, não urgência.
