---
titulo: "Ambiente Beta da CBS fecha na segunda, 14/12: onde continuar testando a nota e o cálculo até janeiro"
resumo: A Receita fecha o ambiente Beta da CBS em 14 de dezembro para preparar a entrada em produção. O Piloto, o simulador e as APIs seguem no ar. Veja o que isso muda para quem testa e um roteiro de testes para a semana.
titulo_seo: "Beta da CBS fecha em 14/12: onde continuar testando"
data: 2026-12-12
aviso: cbs-marco
categoria: Reforma Tributária
tags: [reforma tributária, CBS, ambiente beta, ambiente piloto, simulador, DeRE, 2027]
fontes:
  - Receita Federal, Ambiente Beta da CBS será fechado a partir de 14 de dezembro para preparar entrada em produção (11/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/reforma-tributaria-do-consumo-ambiente-beta-da-cbs-sera-fechado-a-partir-de-14-de-dezembro-para-preparar-entrada-em-producao
  - Receita Federal, Liberadas novas APIs para apuração de CBS (11/12/2026) | https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/liberadas-novas-apis-para-apuracao-de-cbs
  - Receita Federal, Reforma Tributária do Consumo | https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/programas-e-atividades/reforma-consumo
checagem:
  - Confirmar na página da Receita se há data prevista para a abertura do ambiente de produção da CBS; a notícia fala em operação oficial a partir de janeiro de 2027, sem dia exato
  - Confirmar com o fornecedor do sistema emissor se ele usa o Beta, o Piloto ou ambos nos testes
  - Os exemplos de roteiro de testes são sugestões do blog, não orientação da Receita
---

Se o seu sistema emissor de notas vem testando a CBS no ambiente **Beta** da Receita, a segunda-feira, **14 de dezembro**, muda a rotina. A Receita Federal anunciou na sexta, 11/12, que o Beta será fechado a partir dessa data.

## O que a Receita informou

- O Beta foi aberto em 12 de janeiro de 2026, para contribuintes, profissionais e desenvolvedores testarem as regras.
- O fechamento serve para **limpar as bases de dados e reconstruir as estruturas** que vão operar oficialmente no começo de 2027. A Receita descreve como preparação para a entrada em produção, com foco em estabilidade e integridade dos dados.
- O ambiente **Piloto** (produção restrita) continua totalmente disponível para testes.
- O **simulador**, as funcionalidades de pagamento e as **APIs** de integração seguem funcionando.
- As Declarações de Regimes Específicos (**DeRE**) transmitidas continuam sendo recebidas e alimentam o Beta, mas a empresa **não verá atualizações nesse ambiente até o fim do ano**.

A notícia não informa se o Beta volta a abrir.

## E as APIs novas?

No mesmo dia, a Receita liberou novas APIs de apuração assistida da CBS: consulta de débitos, créditos, pagamentos e recolhimentos como adquirente, e, como novidade, a **emissão de DARF** para pagamento como contribuinte e para recolhimento como adquirente. A mudança maior é no layout de entrada para gerar os DARF. É assunto do desenvolvedor do seu sistema, não do dono da loja, mas vale perguntar a ele se já viu.

## O que isso muda para você

| Quem é você | O que fazer |
|---|---|
| Dono de loja ou prestador, sem sistema próprio | Nada no Beta. Pergunte ao fornecedor do sistema se ele migra os testes para o Piloto |
| Empresa com sistema próprio ou desenvolvedor contratado | Migrar para o Piloto e revisar o layout dos DARF nas APIs novas |
| Contador ou escritório | Usar o Piloto e o simulador para ensaiar casos dos clientes |

## Um roteiro de teste para esta semana (exemplo)

Uma loja de materiais de construção de Uberaba tem três tipos de operação que dão mais dor de cabeça. Ela pede ao fornecedor do sistema para testar, no Piloto ou no simulador, uma operação de cada tipo:

1. Uma **venda comum** a cliente empresa, para ver como o crédito aparece.
2. Uma **devolução** de mercadoria, para conferir o estorno. Veja [o que acontece com o crédito na devolução](/blog/reforma-devolucao-cancelamento-nota-credito-ibs-cbs/).
3. Uma **bonificação ou retirada do dono**, que a lei trata de forma própria. Veja [brinde, bonificação e retirada](/blog/reforma-brinde-bonificacao-retirada-dono-incide-ibs-cbs/).

Três testes que valem mais do que trinta vendas iguais. Para saber como usar o simulador, leia [como testar antes de emitir](/blog/simulador-calculadora-tributos-ibs-cbs-como-testar-antes-de-emitir/).

## O que fazer agora

1. Pergunte ao fornecedor do sistema, hoje, se os testes dele rodam no Beta. Se rodam, peça a data em que migram para o Piloto.
2. Anote os três casos mais difíceis da sua operação e peça que sejam testados.
3. Guarde os resultados. Quando a produção abrir em janeiro, eles são o seu ponto de comparação.
4. Converse com o contador sobre quem na empresa confere o crédito de compra todo mês.
