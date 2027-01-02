---
titulo: "Meu contador pediu os XMLs das notas fiscais. O que é isso e como eu envio?"
resumo: O XML é o arquivo oficial da nota fiscal eletrônica, e o PDF é só uma cópia para leitura. Veja onde pegar o XML das notas de venda e de compra, como enviar e por quanto tempo guardar.
titulo_seo: "XML da nota fiscal: o que é e como enviar ao contador"
data: 2026-12-02
atualizado: 2027-01-01
categoria: Gestão e Controladoria
tags: [XML, nota fiscal, NF-e, contador, documentos, rotina]
fontes:
  - Portal Nacional da NF-e, Encaminhamentos e orientações | https://www.nfe.fazenda.gov.br/portal/principal.aspx
  - Lei nº 5.172/1966 (Código Tributário Nacional), Planalto | https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm
  - Portal do Simples Nacional, Receita Federal | https://www8.receita.fazenda.gov.br/simplesnacional/
  - Lei Complementar nº 214/2025 (IBS e CBS), Planalto | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm
checagem:
  - Os sites oficiais não abriram durante a redação (rede do ambiente restrita); confirmar que os links de fontes abrem e tratam do assunto
  - Confirmar o prazo de guarda do XML (o texto diz que, em regra, acompanha o prazo de cinco anos em que o Fisco pode cobrar; a regra exata depende do tributo e do estado)
  - Confirmar o caminho de consulta de notas de compra pela chave de acesso no Portal Nacional da NF-e e a necessidade de certificado digital para baixar em lote
  - O texto descreve a lógica geral da NFS-e padrão nacional; confirmar como o seu município disponibiliza o arquivo
---

"Manda os XMLs do mês." A mensagem chega no dia 3, o dono da empresa olha para o celular e responde: "mas eu já mandei os PDFs". Eles não servem. O contador não está sendo exigente: o XML é o que permite lançar a nota certa, conferir valores e, em alguns casos, calcular o imposto com precisão.

## O que é o XML da nota

A nota fiscal eletrônica (NF-e para produtos, NFS-e para serviços) existe em dois formatos:

- **PDF (DANFE ou o espelho da nota):** é o que você imprime ou manda por WhatsApp. É só uma **representação** do documento.
- **XML:** é o arquivo que contém todos os dados da nota e a assinatura digital. É ele o documento fiscal de verdade.

O PDF é como a foto de um contrato; o XML é o contrato. O contador consegue ler o PDF, mas precisa digitar cada item. Com o XML, o sistema contábil importa tudo sozinho, sem erro de digitação.

## Para que o contador usa

- **Escriturar vendas e compras** sem digitar nota por nota.
- **Conferir se o faturamento declarado bate** com as notas emitidas.
- **Separar produtos e serviços** por atividade, quando isso muda o imposto.
- **Identificar nota cancelada ou duplicada** antes de apurar o mês.
- **Preparar 2027:** na lógica da Reforma Tributária, o crédito de IBS e CBS está ligado ao documento fiscal. Para quem optar pelo regime regular, ter o XML de cada compra deixa de ser conveniência e vira rotina.

## Onde pegar o XML

**Das suas vendas (você emite):**

1. No sistema emissor de notas, procure "exportar XML" ou "baixar arquivos".
2. Escolha o período e baixe todos de uma vez, geralmente em um arquivo compactado.
3. Se emite no portal da prefeitura (NFS-e), há uma opção de baixar o arquivo da nota; o caminho muda por município.

**Das suas compras (o fornecedor emite):**

1. O fornecedor deve enviar o XML junto com a mercadoria, por e-mail. Peça isso na compra.
2. Se não enviou, consulte pela **chave de acesso** (os 44 números da nota) no Portal Nacional da NF-e. O portal permite baixar o XML.
3. Para baixar em lote, o contador pode usar o certificado digital da empresa. Pergunte se ele faz esse download automático.

Para conferir se a nota que chegou é verdadeira, veja [como conferir a nota fiscal do fornecedor pela chave de acesso](/blog/conferir-nota-fiscal-fornecedor-chave-acesso/).

## Exemplo numérico

Uma loja de material de construção emitiu 120 notas de venda e recebeu 85 notas de compra em novembro. Mandou o PDF de 60 das compras. O contador tem que digitar as 60 e correr atrás das 25 que faltaram. Com 85 XMLs, o lançamento é automático em minutos. Se cada nota digitada leva 3 minutos, só as 60 notas custam 180 minutos, ou 3 horas de trabalho por mês, que o escritório acaba repassando ou atrasando em outro lugar.

## Como enviar

- **Uma pasta por mês**, com nome no padrão `2026-11-notas-venda` e `2026-11-notas-compra`.
- **Arquivo compactado (.zip)** com todos os XMLs do mês, enviado por e-mail ou pelo sistema do escritório.
- **Sem renomear os arquivos.** O nome costuma ser a chave de acesso, e é ela que o contador usa para conferir.
- **Mande também as notas canceladas**, se houver. Elas precisam estar registradas.
- **Combine o dia.** A maioria dos escritórios pede os arquivos até o quinto dia do mês seguinte. A lista completa do que enviar está em [o que enviar ao contador todo mês](/blog/guia-definitivo-o-que-enviar-ao-contador-todo-mes/).

## Por quanto tempo guardar

Guarde os XMLs enquanto o Fisco puder cobrar imposto sobre aquela operação. Em regra, o prazo de cobrança é de cinco anos, contados conforme a regra de cada tributo. Na prática, faça cópia em nuvem e em um HD, e **não confie só no sistema emissor**: se o plano acabar ou o fornecedor sair do ar, você perde o acesso. O ideal é que o contador também mantenha uma cópia.

## O que fazer agora

1. Abra o sistema emissor e baixe os XMLs das suas vendas do último mês fechado.
2. Peça ao contador se ele já baixa as compras pela chave ou se precisa que você envie.
3. Crie as pastas do mês e combine com o contador o dia de envio.
4. No fim de cada ano, faça cópia de todos os XMLs em um local separado. Se ainda não guardou os de 2026, comece por eles.
5. Para as dúvidas sobre tipos de nota, veja [NF-e, NFC-e e NFS-e: quando usar cada uma](/blog/guia-nota-fiscal-nfe-nfce-nfse-quando-usar/).

O formato de envio e o prazo variam por escritório, e os detalhes de cada tributo dependem do seu regime. Confirme com seu contador.
