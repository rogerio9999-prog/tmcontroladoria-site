---
titulo: "Reforma tributária: o cashback da CBS na fatura de 2027 e o que o prestador de serviço essencial precisa preparar"
resumo: A Receita publicou o comunicado do Cashback Desconto da CBS: com o adiamento da CBS, ele vale para consumo a partir de março de 2027, com limite de R$ 37 por documento fiscal. Veja as regras e um exemplo de cálculo.
titulo_seo: "Cashback da CBS na fatura: o que o prestador prepara"
data: 2026-12-18
aviso: cbs-marco
atualizado: 2026-12-29
categoria: Reforma Tributária
tags: [cashback, CBS, nota fiscal, energia, água, gás, telecomunicações, 2027, reforma tributária]
fontes:
  - Receita Federal, Comunicado: Cashback Desconto da Contribuição sobre Bens e Serviços (CBS) (14/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-cashback-desconto-da-contribuicao-sobre-bens-e-servicos-cbs
  - Lei Complementar nº 214/2025, texto compilado (Planalto) | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214compilado.htm
checagem:
  - O comunicado foi lido pelo resumo do portal da Receita. Conferir na íntegra os itens citados: vigência a partir de 01/01/2027 (item 1.2), limite de R$ 37,00 por documento fiscal para cada serviço essencial (item 6.2), cálculo (item 8.1) e registro no grupo gDevTrib (itens 8.2 a 8.4)
  - O comunicado alterna os termos comunicado e Nota Técnica em alguns itens. Conferir a terminologia na versão oficial
  - Conferir a correspondência dos modelos de nota citados: NFCom (comunicação), NF3e (energia elétrica), NFGás (gás) e NFAg (água)
  - Os números do exemplo, inclusive o percentual de 50%, são ilustrativos. O percentual real é informado pela Receita por beneficiário e o post não afirma qual é
  - O texto vale até a Receita publicar o ato normativo definitivo. Conferir se saiu algo novo antes de implantar
---

A partir de março, parte da CBS pode voltar como **desconto na própria fatura** de luz, água, gás ou internet das famílias de baixa renda. Para o consumidor é uma boa notícia. Para a empresa que emite essa fatura, é mais uma regra no sistema de nota fiscal.

Em 14/12/2026, a Receita Federal publicou o comunicado do **Cashback Desconto da CBS**, que orienta os prestadores a implementar esse desconto. Quem tem um provedor de internet, uma pequena empresa de telecomunicações ou presta serviço de água ou gás em escala regional precisa ler com atenção. Quem não presta esses serviços pode usar o texto para entender como a reforma chega ao caixa do cliente.

## Quem entra e quando começa

Segundo o comunicado:

- **Quem emite o desconto:** prestadores de fornecimento domiciliar de energia elétrica, abastecimento de água, esgotamento sanitário, gás canalizado e telecomunicações. A telefonia móvel pré-paga fica de fora.
- **Quem recebe:** famílias de baixa renda, identificadas pela Receita Federal.
- **Quando vale:** o comunicado de 14/12 previa as faturas emitidas a partir de 1º de janeiro de 2027. Com o adiamento da CBS, anunciado em 24/12, o cashback passou a valer para compras e serviços a partir de **março de 2027**. As orientações seguem valendo até a Receita publicar o ato normativo definitivo.

Para entender quem tem direito ao cashback e como a lei trata o tema, veja o post [cashback do IBS e da CBS](/blog/cashback-ibs-cbs-baixa-renda/).

## Como a conta funciona

O comunicado define que o desconto é o **valor líquido da CBS** sobre os itens elegíveis, multiplicado pelo **percentual informado pela Receita** para aquela família. Há dois limites:

- o desconto não pode passar de **R$ 37,00 por documento fiscal**, para cada serviço essencial;
- ele também não pode ser maior que o valor líquido da CBS dos itens elegíveis.

O valor precisa aparecer no grupo próprio do documento fiscal (o grupo gDevTrib) e nas informações complementares, e reduz o valor cobrado do cliente.

### Exemplo numérico (valores e percentual fictícios)

Um provedor de internet de uma cidade do Triângulo Mineiro emite fatura com **CBS líquida de R$ 24,00** sobre os itens elegíveis. Suponha que a Receita informe **50%** para aquela família.

- Desconto: R$ 24,00 × 50% = **R$ 12,00**, abaixo do teto de R$ 37,00.
- O cliente paga R$ 12,00 a menos na fatura.

Agora uma fatura maior, com CBS líquida de R$ 90,00 e o mesmo percentual:

- Conta pelo percentual: R$ 90,00 × 50% = R$ 45,00.
- Como o limite é R$ 37,00 por documento fiscal, o desconto fica em **R$ 37,00**.

O percentual real não está neste texto de propósito: ele vem da Receita, família por família.

## Regras que mais dão problema no dia a dia

| Situação | O que o comunicado diz |
|---|---|
| Quem pode receber | CPF com status OK e indicador de cashback verdadeiro; nota em nome de integrante da família elegível; consumo residencial |
| Uma concessão por família | Uma por mês e por tipo de serviço, com exceções para períodos de aferição diferentes |
| Fraude ou consumo irregular | O benefício não se aplica |
| Desconto dado de boa-fé | O prestador não pode cobrar de volta depois |
| Benefício não concedido | O prestador registra o caso e a Receita trata pela sistemática de Cashback Devolução |

A integração com a Receita usa uma interface de consulta (API) com autenticação e limite de acessos por hora, descrito nos anexos do comunicado. Isso é conversa para o desenvolvedor do sistema, não para o balcão.

## Por que isso importa mesmo para quem não presta esses serviços

Três motivos práticos:

1. **O modelo de desconto na nota vem com cadastro do cliente.** O CPF correto na nota passa a ter efeito financeiro para o consumidor.
2. **A Receita está definindo detalhes de nota fiscal por setor.** O mesmo padrão aparece no ato que consolidou as regras dos documentos fiscais eletrônicos, que você pode ver em [Ato Conjunto RFB/CGIBS e os 12 documentos fiscais](/blog/ato-conjunto-rfb-cgibs-12-documentos-fiscais-eletronicos-o-que-muda/).
3. **Seu cliente pessoa física pode perguntar** por que a fatura de um serviço essencial veio com desconto de tributo. Você, como empresa, só precisa saber que a regra é do prestador de serviço essencial.

## O que fazer agora

1. Se a sua empresa presta algum dos serviços da lista, envie o comunicado ao fornecedor do sistema de faturamento e peça um **cronograma de teste** antes de janeiro.
2. Pergunte como o sistema vai registrar o desconto no documento fiscal e nas informações complementares.
3. Defina quem atende o cliente que reclamar de desconto que não apareceu. O comunicado trata o caso de benefício não concedido.
4. Se você não presta esses serviços, nada muda na sua nota. Mantenha o cadastro de clientes com CPF correto e leia o resumo da [prática da reforma na nota fiscal](/blog/cclasstrib-cst-nfe-cadastro-produtos/).
5. Fale com o contador antes de qualquer ajuste de sistema. A regra definitiva ainda será publicada pela Receita.
