---
titulo: "Como conferir se a nota fiscal do fornecedor é válida antes de lançar na contabilidade"
resumo: Nota com chave de acesso errada, cancelada ou de outro CNPJ vira dor de cabeça no fechamento. Veja como consultar a NF-e em poucos minutos e o que olhar em cada campo antes de pagar.
titulo_seo: "Como conferir se a nota do fornecedor é válida"
data: 2026-11-30
categoria: Gestão e Controladoria
tags: [NF-e, chave de acesso, fornecedor, conferência, fechamento, contas a pagar]
fontes:
  - Portal Nacional da NF-e, consulta de documento fiscal | https://www.nfe.fazenda.gov.br/portal/principal.aspx
  - Receita Federal, Nota Fiscal Eletrônica | https://www.gov.br/receitafederal/pt-br
  - Lei Complementar nº 123/2006, Planalto | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm
checagem:
  - Os sites oficiais não abriram durante a redação (rede do ambiente restrita). Confirmar que o link do Portal Nacional da NF-e abre a consulta pública por chave de acesso
  - Confirmar que a chave de acesso da NF-e tem 44 dígitos e que a consulta mostra a situação (autorizada, cancelada ou denegada)
  - O texto trata de NF-e (produtos). Para nota de serviço (NFS-e), a consulta varia conforme o município e o padrão nacional; confirmar com o contador
---

Final de ano é época de empresa acertar contas com fornecedor. E é nessa correria que aparece o problema: a nota chega por e-mail ou WhatsApp, o financeiro paga, o contador lança, e só no fechamento alguém descobre que a nota foi **cancelada**, que o CNPJ é de outra empresa ou que o PDF nem corresponde a uma nota autorizada.

Conferir leva poucos minutos e evita pagar duas vezes, perder crédito e carregar despesa que não existe.

## O que é a chave de acesso

Toda NF-e (nota fiscal eletrônica de produtos) tem uma **chave de acesso de 44 dígitos**. Ela aparece no DANFE (o PDF da nota), perto do código de barras. É como o CPF da nota: com ela, qualquer pessoa consulta o documento no site oficial.

Dentro da chave estão, entre outros dados, o estado, o mês e ano da emissão, o CNPJ do emitente, o modelo, a série e o número. Por isso uma chave "digitada com erro" simplesmente não encontra nada.

## Passo a passo da conferência

1. **Copie a chave** do PDF (ou leia o código de barras com o celular). Evite digitar à mão.
2. **Abra a consulta pública** no Portal Nacional da NF-e e informe a chave.
3. **Olhe a situação:** a nota precisa constar como autorizada. Cancelada ou denegada não vale como compra.
4. **Compare os dados** com o pedido: CNPJ de quem vendeu, seu CNPJ como destinatário, valor total e itens.
5. **Guarde o XML**, não só o PDF. É o XML que o contador usa para escriturar e, a partir de 2027, para conferir os créditos de IBS e CBS (veja [conferir crédito nas notas de compra](/blog/conferir-credito-ibs-cbs-notas-de-compra-rotina-mensal/)).

## O que conferir em cada campo

| Campo | O que verificar |
|---|---|
| Destinatário | É o CNPJ da sua empresa, com razão social correta? |
| Emitente | É o mesmo CNPJ que vai receber o pagamento? |
| Valor total | Bate com o combinado, com frete e descontos? |
| Itens | Descrição, quantidade e valor unitário coincidem com o pedido? |
| Data de emissão | Está no mês da compra ou da entrega? |
| Situação | Autorizada, sem cancelamento posterior? |

Se o boleto veio em nome de outro CNPJ, **pare antes de pagar**. Pagar a terceiros por engano é um dos golpes mais comuns em pequenas empresas, e a nota pode estar perfeita enquanto o boleto foi trocado.

## Exemplo prático

Uma oficina de Uberaba compra peças de um distribuidor. A nota chega em PDF, o dono paga o boleto e manda tudo ao contador. No fechamento, a consulta mostra que a nota foi **cancelada** pelo fornecedor dois dias depois, e uma nova foi emitida com outro número.

- Sem a conferência: a oficina escritura a nota cancelada, paga a segunda nota quando ela chega e fica com uma despesa duplicada.
- Com a conferência: o dono percebe a troca, pede ao fornecedor a devolução do primeiro pagamento ou o abatimento na nova nota, e a contabilidade registra uma só compra.

## Quando a nota é de serviço

A NFS-e (nota de serviço) segue o município do prestador, embora o padrão nacional esteja se espalhando entre empresas do Simples. A lógica da conferência é a mesma: confirme se a nota existe no sistema da prefeitura ou no emissor nacional, se o tomador é o seu CNPJ e se o valor bate com o contrato. Em dúvida sobre retenção de ISS, veja [retenção de ISS por empresa do Simples](/blog/retencao-iss-empresa-simples-nacional/).

## O que fazer agora

- Defina quem confere as notas de compra na empresa e em que dia da semana.
- Antes de pagar qualquer boleto, consulte a chave e compare o CNPJ do boleto com o do emitente.
- Peça sempre o XML ao fornecedor e envie ao contador junto com o PDF.
- Notas com divergência: não lance, não pague, e resolva com o fornecedor por escrito.
- No fechamento de dezembro, separe as notas de compra do ano com pendência e leve ao contador. Para o roteiro completo, veja [o que enviar ao contador todo mês](/blog/guia-definitivo-o-que-enviar-ao-contador-todo-mes/).

A decisão sobre como escriturar cada nota depende do regime da empresa. Em caso de dúvida, fale com seu contador.
