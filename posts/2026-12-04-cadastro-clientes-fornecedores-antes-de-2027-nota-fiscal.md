---
titulo: "Cadastro de clientes e fornecedores antes de 2027: o que a nota fiscal da reforma vai exigir de você"
resumo: Com CBS e IBS na nota, um cadastro errado de cliente ou produto gera nota errada e crédito errado. Veja o que revisar no seu sistema em dezembro, com exemplo de uma loja de Uberaba.
titulo_seo: "Cadastro de clientes e fornecedores para 2027"
data: 2026-12-04
aviso: cbs-marco
categoria: Reforma Tributária
tags: [Reforma Tributária, NF-e, cadastro de clientes, cClassTrib, NCM, 2027, emissor de nota]
fontes:
  - Lei Complementar nº 214/2025, texto compilado, Planalto | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214compilado.htm
  - Receita Federal, Reforma Tributária do Consumo | https://www.gov.br/receitafederal/pt-br/assuntos/reforma-tributaria
  - Portal Nacional da NF-e, Reforma Tributária (notas técnicas) | https://www.nfe.fazenda.gov.br/
checagem:
  - Os sites oficiais não abriram durante a redação (rede do ambiente restrita). Confirmar que os links de fontes abrem e tratam do assunto
  - Confirmar nas notas técnicas vigentes da NF-e quais campos de CBS e IBS passam a ser obrigatórios e a partir de quando; o texto trata os campos de forma geral, sem listar nomes de tags
  - Confirmar que o regime do destinatário (Simples ou regime regular) influencia o crédito que ele toma, conforme a LC 214/2025; o texto descreve isso de forma geral
  - Confirmar que o município e a UF do destinatário passam a importar para o IBS (cobrança no destino); o texto descreve de forma geral
---

O sistema emite a nota, o cliente reclama que o crédito não apareceu, e a causa é um cadastro de três anos atrás: regime errado, município errado, produto com classificação genérica. Hoje isso passa batido. Com a CBS e o IBS destacados na nota, passa a custar dinheiro.

A Reforma Tributária muda a nota fiscal de um documento que só registra a venda para um documento que **informa tributos, base e tratamento de cada item**. Tudo isso nasce do cadastro. Este post é o roteiro para revisar o seu em dezembro.

## Por que o cadastro passa a pesar mais

Três mudanças ligam a nota ao cadastro:

- **Produto ou serviço:** o tratamento tributário (alíquota normal, reduzida, zero) depende da classificação do item. Veja [cClassTrib e CST no cadastro de produtos](/blog/cclasstrib-cst-nfe-cadastro-produtos/).
- **Destino da operação:** o IBS é cobrado no destino, então município e estado do cliente passam a importar mais. Veja [venda para outro estado](/blog/venda-para-outro-estado-reforma-tributaria-destino/).
- **Regime do cliente:** o crédito que o comprador aproveita depende de ele estar no Simples ou no regime regular. Veja [comparar fornecedor do Simples e do regime regular](/blog/comparar-fornecedor-simples-regime-regular-2027/).

Se algum desses dados está desatualizado, a nota sai com informação errada, e quem sofre é o cliente, que perde crédito, e você, que recebe pedido de nota corrigida.

## O que revisar no cadastro de clientes

1. **CNPJ ou CPF:** confira se bate com a Receita. Cliente que mudou de razão social ou de endereço mantém o CNPJ, mas o cadastro antigo fica para trás.
2. **Endereço e município:** campo completo, com o município correto. "Uberlândia" digitado como "Uberlandia" ou com bairro no lugar do município é erro comum.
3. **Regime tributário:** Simples, Lucro Presumido, Lucro Real ou pessoa física. Cliente que migrou de regime em 2026 ou vai migrar em 2027 precisa de atualização.
4. **Inscrição estadual e situação:** contribuinte, isento ou não contribuinte.
5. **E-mail para envio do XML:** o cliente empresa vai usar o XML para o crédito. Veja [o que é o XML e como enviar](/blog/contador-pediu-xml-das-notas-o-que-e-como-enviar/).

## O que revisar no cadastro de produtos e serviços

- **NCM** (código da mercadoria) ou código do serviço, conforme o caso: itens genéricos ("diversos", "outros") são o maior risco.
- **Classificação para CBS e IBS:** o seu sistema ou o contador definem a que o item pertence. Se o fornecedor de software ainda não atualizou, pergunte quando vai.
- **Unidade e descrição:** o texto da nota deve permitir que o cliente identifique o que comprou.

## Exemplo com uma loja de Uberaba

Uma loja de materiais de construção em Uberaba tem 400 clientes cadastrados e 1.200 itens. Ela faz uma conferência de amostra em 40 clientes (10%) e encontra 6 com regime desatualizado ou município com erro de digitação. Isso é 15% da amostra (6 ÷ 40 = 0,15). Projetado para a base inteira, daria algo em torno de 60 cadastros com problema, número que serve só de ordem de grandeza.

Na prática, a loja não precisa conferir um por um em dezembro. Ela começa pelos clientes que compram todo mês e que são empresas, porque são os que dependem de crédito. Os consumidores finais, com compra eventual, ficam para uma segunda rodada.

## Fornecedores também

Do outro lado, o cadastro de fornecedores serve para você **conferir o crédito**. Se o regime do fornecedor está errado no seu sistema, a sua conferência de crédito sai errada. O hábito de comparar a nota recebida com o cadastro está em [conferir a nota do fornecedor pela chave de acesso](/blog/conferir-nota-fiscal-fornecedor-chave-acesso/).

## O que fazer agora

- Peça ao fornecedor do seu emissor de nota a data em que ele vai liberar os campos novos e uma lista do que será preciso preencher.
- Exporte a base de clientes e produtos e ordene por faturamento: comece pelo topo.
- Corrija primeiro o que está claramente errado: município, CNPJ, regime.
- Marque os itens genéricos e peça ao contador a classificação correta.
- Defina uma pessoa responsável por manter o cadastro atualizado em 2027. Quem cadastra um cliente novo já deve preencher tudo certo.
