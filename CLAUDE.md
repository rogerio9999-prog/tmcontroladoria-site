# TM Controladoria — site e blog

Site institucional + blog da TM Controladoria e Soluções Contábeis (Uberaba/MG).
Público: donos de pequenas e médias empresas (Simples Nacional, Presumido), MEIs e pessoas físicas com renda além do salário.

## Estrutura

- `index.html`, `parceiros.html`, `styles.css` — páginas institucionais (HTML estático, editadas à mão).
- `missao-visao-e-valores/`: página sobre a empresa (lista `PAGINAS_EMPRESA` no `build.py`). Texto institucional: não altere sem pedido do escritório.
- `blog.css` — estilos do blog. `site.js` — menu, eventos de contato, formulário e aviso de cookies.
- `assets/fontes/`: letras do site (DM Sans e Playfair Display). Não usar o Google Fonts: página nova copia as linhas `rel="preload"` das páginas existentes.
- **Topo, rodapé e dados da empresa saem do `build.py`** (constantes no começo do arquivo e funções `header`/`footer`). Nas páginas estáticas, os marcadores `<!-- TOPO -->`, `<!-- RODAPE -->`, `<!-- ENDERECO -->`, `<!-- FORMULARIO -->` e `<!-- DADOS:EMPRESA -->` são trocados no build. Nunca escreva endereço, CNPJ ou telefone à mão em uma página. `CRC_EMPRESA`, `GA4_ID` e `WEB3FORMS_KEY` vazios ficam desligados e não aparecem no site.
- `posts/*.md` — um arquivo por artigo. **É aqui que o conteúdo diário entra.**
- `paginas/*.md`: página fixa `/blog/calendario-de-obrigacoes/`, no formato de um post, fora das listas e dos feeds. **No primeiro dia útil de cada mês, a rotina atualiza essa página no mesmo PR do artigo:** confere a seção do mês na Agenda Tributária da Receita (uma página por dia), corrige o que mudou, põe o link da página do dia em cada data conferida, ajusta a frase que diz qual mês já foi conferido e muda o campo `atualizado`. Artigo novo sobre prazos linka para ela.
- **Endereço de artigo nunca é apagado nem trocado sem redirecionamento.** Ao juntar dois artigos, leve o conteúdo para o que fica, apague o outro arquivo e ponha o endereço antigo em `REDIRECIONAMENTOS`, no `build.py`. Em 18/01/2027 os artigos de prazos de 2026 passam sozinhos a levar ao calendário (`PRAZOS_QUE_FICAM` lista as exceções).
- `build.py` — gera o site completo em `_site/` (listagem, categorias, artigos, RSS, sitemap e os 3 últimos posts na home, no marcador `<!-- BLOG:ULTIMOS -->` do index.html).
- `capas.py` — 12 estilos de capa que se alternam (posts do mesmo dia nunca repetem estilo). Gera as imagens de capa de cada post no build: `capa.jpg` (1200x630, prévia de link) e `instagram.jpg` (1080x1350, feed do Instagram e do Facebook, também no RSS). O `instagram.jpg` usa 5 modelos próprios (editorial escuro, claro minimalista, dados claro, textura com vidro e dados escuro), alternados entre os posts do dia sem repetir. Nas redes, o artigo de segunda, quarta e sexta vai para o feed: Instagram com o layout fixo da marca (`feed.jpg`, base em `assets/feed-base.jpg`), Facebook e LinkedIn com o `instagram.jpg`. O de terça e quinta vai para os Stories do Instagram e do Facebook (`story.jpg`, 1080x1920, sempre com a logomarca; o layout fixo do feed é o 6º modelo e reveza com os outros 5) e não sai no LinkedIn, que não tem Stories. Os dias ficam em `DIAS_FEED_REDES`, no build.py, e o Make decide pelo nome do arquivo. Fontes em `fonts/`. Não precisa fazer nada por post: a capa sai do título, da categoria e do resumo. Só posts com `data` a partir de 28/11/2026 (`CAPAS_A_PARTIR` no build.py) ganham capa; os anteriores usam a imagem padrão do site.
- `videos/` — vídeos do menu "Vídeos". Cada um são 3 arquivos com o mesmo nome: `slug.md` (cabeçalho com `titulo`, `resumo`, `data`, `duracao` em segundos e `fontes` opcional; no corpo, o texto da narração), `slug.mp4` (720x1280, até uns 10 MB) e `slug.jpg` (capa, 720x1280). O build cria `/videos/`, a página de cada vídeo e os dados estruturados. A rotina diária não mexe nesta pasta.
- `.github/workflows/deploy.yml` — publica no GitHub Pages a cada push na `main` e todo dia às 06:00.

Comandos: `python build.py` (gera), `python build.py --serve` (gera e serve em localhost:8000), `python build.py --rascunhos` (inclui rascunhos e datas futuras).
O build **falha** se um post tiver campo obrigatório faltando, categoria inválida ou slug repetido. Rode-o sempre antes de abrir o PR.

## Formato de um post

Nome do arquivo: `posts/AAAA-MM-DD-slug-curto.md` (o slug vira a URL `/blog/slug-curto/`).

```markdown
---
titulo: "Título claro, com o benefício ou a dúvida do leitor"
resumo: Uma ou duas frases (até ~200 caracteres). Vira a meta description e o texto do card.
titulo_seo: Título curto para o Google (até 55 caracteres)
descricao: Descrição para o Google (até 155 caracteres)
data: 2026-11-15
categoria: Simples Nacional
tags: [tag 1, tag 2, tag 3]
fontes:
  - Nome da norma ou página oficial | https://url-oficial
checagem:
  - Ponto que o revisor humano precisa conferir antes de aprovar
---

Texto em Markdown, começando direto pelo gancho (sem repetir o título).
```

- Use aspas no título quando ele tiver dois-pontos no início ou caracteres especiais.
- Categorias válidas (exatamente assim): `Reforma Tributária`, `Simples Nacional`, `MEI`, `Prazos e Agenda`, `Pessoa Física`, `Trabalhista e Folha`, `Gestão e Controladoria`.
- `titulo_seo` (até 55 caracteres, sem "| TM", que o build acrescenta) e `descricao` (até 155): **preencha sempre em posts novos**. São o título e o texto que aparecem no Google. O `titulo_seo` não pode repetir o de outro post. O `titulo` completo continua na página, nas redes e no feed.
- `servico` (opcional): pasta da página de serviço que o artigo recomenda. Sem ele, vale a da categoria. Em artigos sobre abrir empresa, use `servico: abertura-de-empresa`; nos artigos sobre trocar de contador, `servico: trocar-de-contador-em-uberaba`. O link para o serviço é inserido pelo build: não escreva outro.
- Campos opcionais: `atualizado: AAAA-MM-DD`, `rascunho: true`, `autor`, `slug`.
- `aviso` (opcional): mostra no topo do artigo um aviso de mudança de regra. Os textos ficam em `AVISOS`, no build.py (hoje: `cbs-marco` e `mei-2027`). Use para artigos antigos quando uma regra muda; artigos novos já devem ser escritos com a regra atual.
- Regras que mudaram no fim de 2026 e devem ser respeitadas nos artigos novos: cobrança de CBS, IBS e Imposto Seletivo só a partir de 01/03/2027; limite do MEI de R$ 110 mil em 2027 e R$ 140 mil a partir de 2028, com até 2 empregados (LC 238/2026); jornada de 42 horas, divisor 210 e dois dias de repouso desde 16/12/2026 (EC 141/2026, Decreto 13.173/2026); salário mínimo de R$ 1.743 (Decreto 13.219/2026); a opção das empresas pelo Simples não é mais em janeiro (Resolução CGSN 186/2026).
- Campo opcional `grafico` (2 a 5 linhas `Rótulo | valor`) e `grafico_centro` (texto curto no meio): quando o post tem um exemplo que divide um total em partes (ex.: lucro dividido entre reserva e sócios), a imagem do Instagram vira um gráfico de rosca. Use só números que estão no texto do post. Exemplo:
  ```
  grafico:
    - Reserva na empresa | 36.000
    - Sócio A | 42.000
  grafico_centro: R$ 120 mil
  ```
- `checagem` **não aparece no site**: serve só para a revisão. Liste nele toda afirmação de que você não tem certeza absoluta (alíquotas, prazos, números de normas, links).
- Post com `data` futura só aparece no site a partir daquele dia (o deploy roda diariamente às 06:00).
- Na arte e na legenda do Instagram, o "Guia definitivo" do começo do título é retirado automaticamente (`titulo_instagram` no build.py). Não é preciso usar "Guia definitivo" no título.
- As redes sociais (Instagram, Facebook e LinkedIn) recebem só os posts com `data` de segunda a sexta. Os de sábado e domingo saem normalmente no blog, mas ficam fora de `/instagram.xml` e `/facebook.xml`.

## Rotina: 1 artigo por dia útil

De segunda a sexta, produzir **1 artigo**, em **um Pull Request** (`posts/AAAA-MM-DD`) para revisão. Sábado e domingo não há artigo. **Nunca fazer push direto na `main`.**

Com poucos artigos, cada um precisa ser o mais relevante possível. O tema não segue linha fixa: é escolhido todo dia por comparação.

### Como escolher o tema

1. Leia títulos e resumos de **todos** os arquivos em `posts/`. Tema já coberto não se repete: se a regra mudou, prefira outro tema e registre no PR qual artigo antigo precisa de atualização.
2. Levante **pelo menos 5 candidatos**, misturando novidades oficiais dos últimos 7 dias, dúvidas comuns de quem tem empresa e temas locais de Uberaba.
3. Dê nota de 0 a 3 a cada um em:
   - **Alcance:** quantos donos de pequena empresa, MEIs ou pessoas físicas do público são afetados.
   - **Consequência:** quanto dinheiro, multa ou decisão depende disso.
   - **Procura:** é uma pergunta que alguém digitaria no Google ou faria ao contador.
   - **Uberaba:** ajuda quem procura contador na cidade ou trata de regra local (Prefeitura, SEF-MG, Triângulo Mineiro).
   - **Duração:** continua útil daqui a um ano.
4. Escreva o de maior nota que você consiga confirmar em fonte oficial. Notícia só vence quando muda algo que o leitor precisa fazer ou decidir.
5. Não repita a categoria do artigo do dia útil anterior, e publique ao menos **1 tema local de Uberaba por semana**.
6. Segunda, quarta e sexta o artigo vai para o feed das redes: nesses dias, em empate, prefira o tema de maior alcance.

**Não escrever:** agenda de vencimentos ("prazos da semana", "o que vence de X a Y"), notícia sem efeito prático, detalhe técnico que só interessa a contador, variação de tema já publicado.

Temas locais para começar, quando ainda não houver artigo sobre eles: quanto custa um contador em Uberaba e o que muda o preço; como alterar o contabilista na SEF-MG; ISS em Uberaba, alíquotas e nota de serviço; alvará de funcionamento em Uberaba, passo a passo; abrir clínica ou consultório em Uberaba; MEI em Uberaba, quando virar microempresa; produtor rural na região de Uberaba, CPF ou CNPJ em 2027; Imposto de Renda 2027, documentos para separar.

### Regras de conteúdo (obrigatórias)

- **Precisão acima de tudo.** Não inventar números, alíquotas, prazos, números de lei ou de instrução normativa. Se não tiver certeza, pesquise na fonte oficial; se ainda assim não tiver, escreva de forma que não dependa do número e registre o ponto em `checagem`.
- **Fontes oficiais** em `fontes`, com link: Planalto, Receita Federal, Portal do Simples Nacional, gov.br, DOU, CFC, SEF-MG. Nada de blogs de terceiros como fonte.
- **Datas:** confira o dia da semana de qualquer prazo citado e ajuste para o dia útil correto.
- **Sem promessas** ("pague menos imposto garantido", "zere seus tributos"). Nada de sensacionalismo. A publicidade contábil deve ser sóbria.
- **Sem conselho individual definitivo**: o texto explica a regra e mostra o raciocínio; a decisão do caso concreto é "fale com um contador".
- Não citar clientes, nem valores ou situações reais de clientes.

### Estilo

- Português do Brasil, tom de contador experiente conversando com um dono de empresa: claro, direto, sem juridiquês. Explicar siglas na primeira vez.
- **Nunca use travessão (— ou –)**, em nenhuma parte do post (título, resumo, texto, fontes). Use vírgula, dois-pontos, parênteses ou ponto final. O texto deve soar escrito por uma pessoa. O `build.py` recusa posts com travessão. O hífen comum (-) em palavras compostas continua permitido.
- Evite também outros vícios de texto gerado por IA: frases de efeito vazias ("Não é só X, é Y"), listas de três adjetivos, "Em resumo", "Vale ressaltar", "É importante destacar". Prefira frases curtas e concretas.
- 900 a 1.800 palavras, conforme o tema pedir. Sem encher.
- Abrir com o problema do leitor, não com definição de dicionário.
- Use subtítulos `##`, listas curtas, **um exemplo numérico** sempre que houver cálculo e tabelas quando houver comparação.
- Linkar 1 ou 2 posts relacionados do próprio blog (`/blog/slug/`).
- Quando fizer sentido, mencionar Uberaba ou o Triângulo Mineiro (SEO local), sem forçar.
- Terminar com um "o que fazer agora" prático. O CTA de WhatsApp já é inserido automaticamente: não repita.

### Revisão final (obrigatória, antes de abrir o PR)

O artigo é **publicado automaticamente ao meio-dia** se ninguém intervier. Por isso, depois de escrever, releia-o como revisor:

1. Para **cada** número, alíquota, valor, prazo e número de norma citado, confirme na fonte oficial (WebFetch). Se não confirmar, corrija ou reescreva o trecho sem depender do número.
2. Refaça as contas dos exemplos numéricos com Python.
3. Confira que cada link em `fontes` abre (WebFetch) e trata do assunto citado.
4. Classifique o que sobrou em `checagem`:
   - **Detalhe menor** (ex.: confirmar link alternativo, redação): o post segue normalmente.
   - **Dúvida relevante** (um número, prazo, regra ou alcance da norma que você não conseguiu confirmar e que pode levar o leitor a erro): **não use `rascunho: true`**. O artigo deve ir ao ar no horário. Reescreva o trecho para que ele não dependa da informação não confirmada (explique a regra de forma geral, sem o número, e oriente o leitor a confirmar com o contador) ou retire o trecho. Se o post inteiro depender dela, troque pelo segundo candidato da lista. Registre o ponto em `checagem`.

O artigo da rotina nunca é marcado como rascunho: prefira um texto mais geral e correto a um texto específico e duvidoso.

### Pull Request

Título: `Posts de DD/MM/AAAA`. No corpo: título, resumo em uma frase, **a lista dos candidatos com as notas e por que este venceu**, os pontos que foram reescritos de forma geral por falta de confirmação, se houver, e a lista `checagem` copiada do arquivo, para o revisor ir direto aos pontos de risco.

### Publicação automática

`.github/workflows/auto-publicar.yml` faz o merge dos PRs `posts/...` às 11:45 de Brasília. A contagem começa quando a validação do PR passa: o job `espera` fica parado no ambiente `espera-publicacao` (cronômetro de 380 minutos em Settings > Environments) e o job `publicar` completa os minutos até as 11:45. O agendamento (cron) é só reserva, porque o GitHub o roda de 4 a 9 horas atrasado. Ficam de fora os marcados com a etiqueta `segurar`, os fechados e os que falharam na validação. Posts com `rascunho: true` não aparecem no site; para liberar um, edite o arquivo e mude para `rascunho: false`.

## Datas da Reforma (atualizado em 1º/01/2027)

- A cobrança de CBS, IBS e Imposto Seletivo começa em **1º de março de 2027**. Nunca escreva que começa em janeiro de 2027.
- PIS, COFINS e IPI continuam pelas regras atuais até **28 de fevereiro de 2027**.
- Base: acordo homologado no STF em 21/12/2026 (ADIs 8.053 e 8.071), Comunicado Conjunto RFB/CGIBS de 24/12/2026 e nota do Ministério da Fazenda de 29/12/2026. O julgamento do Plenário está pendente: antes de citar a data, confira se houve decisão nova.
- O texto da LC 214/2025 ainda traz 1º de janeiro de 2027 em vários artigos. Ao citá-los, explique o adiamento.
