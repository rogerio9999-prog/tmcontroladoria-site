---
titulo: "Simulador da Receita para IBS e CBS: como testar uma operação antes de emitir a nota"
resumo: A Receita mantém um simulador online gratuito de IBS e CBS, o mesmo motor usado pelos emissores de nota. Veja o que ele pede, o que devolve e como usar o resultado para conferir preço e enquadramento.
titulo_seo: "Simulador de IBS e CBS da Receita: como usar"
data: 2026-12-10
aviso: cbs-marco
categoria: Reforma Tributária
tags: [Calculadora de Tributos, simulador, IBS, CBS, cClassTrib, nota fiscal, Reforma Tributária]
fontes:
  - Receita Federal, Manual de Serviços da Plataforma RTC (Calculadora de Tributos e Portal Nacional) | https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/reforma-tributaria-do-consumo/manual-servicos-rtc.pdf
  - Portal Nacional da Tributação sobre Bens e Serviços | https://consumo.tributos.gov.br
  - Lei Complementar nº 214/2025, Planalto | https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm
checagem:
  - Entrar no simulador antes de aprovar e confirmar que ele continua disponível em consumo.tributos.gov.br e que a tela pede os campos descritos (local, data, NCM ou NBS, CST e cClassTrib, base de cálculo)
  - Um FAQ mais antigo da Receita dizia que não haveria serviço online de cálculo; o manual mais recente descreve o simulador web como disponível
  - O exemplo numérico usa alíquota hipotética de 10% e redução de 60%, só para ilustrar a conta; não é alíquota oficial
---

O dono de uma empresa de Uberaba precisa fechar o preço de um item para janeiro e não sabe qual será o imposto na nota. Em vez de esperar o sistema, ele pode testar a operação num simulador da Receita. É gratuito e usa o mesmo motor de cálculo que os emissores de nota vão consultar.

## O que é

O manual da Plataforma RTC (Reforma Tributária do Consumo), da Receita, descreve a **Calculadora de Tributos** como um motor único, com duas formas de acesso: um **simulador web**, para uso humano, e uma **API** (conexão entre sistemas), usada por programas emissores de nota e ERPs. O simulador é indicado, segundo o manual, para contribuintes, contadores, advogados e consultores, e funciona em computador, celular ou tablet.

O endereço é o do Portal Nacional da Tributação sobre Bens e Serviços: consumo.tributos.gov.br. O acesso a alguns serviços do portal pede conta gov.br.

## O que o simulador pede

Você informa os dados de uma operação de consumo. No exemplo do manual, os elementos são:

- o **local da operação** (município e estado);
- a **data** em que a operação ocorre;
- o código do produto (**NCM**) ou do serviço (**NBS**);
- a **situação tributária** (CST) e a **classificação tributária** (cClassTrib), que dizem em que regra a operação se enquadra;
- a **base de cálculo** do item.

Depois de clicar em calcular, o simulador mostra, para cada tributo, a alíquota aplicável, o percentual de redução legal, o valor devido e o total da operação. No exemplo do manual, com uma redução de 60%, o resultado traz CBS, IBS estadual e IBS municipal separados. Também aparecem a **memória de cálculo** e a **base legal** aplicada, e dá para gerar um relatório em PDF.

## Para que serve na prática

1. **Conferir o enquadramento.** O manual diz que o simulador serve para validar o tratamento tributário antes da emissão do documento fiscal.
2. **Testar preço.** Você vê quanto de imposto entra no valor e monta a tabela com mais segurança. Veja o raciocínio em [simulação de margem para 2027](/blog/reforma-simulacao-margem-2027-tres-cenarios/).
3. **Mostrar ao contador.** As simulações podem ser salvas e compartilhadas por arquivo, link ou QR Code, o que ajuda a discutir um caso concreto.
4. **Conferir o sistema.** Se o seu emissor calcular um valor diferente do simulador, a diferença é um sinal para investigar.

## Um exemplo de conta (números inventados)

Os números abaixo são **hipotéticos** e servem só para mostrar a leitura do resultado. Suponha uma base de R$ 10.000, uma alíquota de 10% e uma redução de 60%.

- Sem redução: R$ 10.000 x 10% = R$ 1.000.
- Com redução de 60%: R$ 1.000 x (1 - 0,60) = R$ 400.

Se o enquadramento estiver errado e a nota sair sem a redução, o imposto calculado é mais que o dobro do devido (R$ 1.000 contra R$ 400). Por isso o campo de classificação importa tanto: errar nele muda o valor na nota.

## O que o simulador não faz

- **Não decide o seu caso.** Ele aplica a regra aos dados que você digita. Se o NCM ou a classificação estiver errado, o resultado também estará.
- **Não substitui o contador.** Em empresa do Simples, a forma de recolher IBS e CBS depende da opção da empresa. Veja [Simples ou regime regular](/blog/conferir-opcao-simples-ibs-cbs-2027-antes-do-prazo/).
- **Não é cadastro de regra definitiva.** As alíquotas e regras são atualizadas pela Receita com versionamento, e o resultado vale para a data informada.

## O que fazer agora

1. Escolha três produtos ou serviços que mais vendem na empresa e anote o NCM ou NBS de cada um (o contador sabe).
2. Teste cada um no simulador com uma data de 2027.
3. Salve o relatório em PDF e guarde junto ao cadastro do item.
4. Leve as diferenças e dúvidas ao contador antes de mexer na tabela de preço.
