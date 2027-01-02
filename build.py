#!/usr/bin/env python3
"""
Gerador do site + blog da TM Controladoria.

Uso:
    python build.py              gera o site em _site/
    python build.py --serve      gera e abre um servidor local em http://localhost:8000
    python build.py --rascunhos  inclui posts marcados como rascunho e com data futura

Os posts ficam em posts/*.md. Veja CLAUDE.md para o formato e o guia editorial.
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("Falta a biblioteca 'markdown'. Rode: python -m pip install -r requirements.txt")
try:
    import capas
except ImportError:
    sys.exit("Falta a biblioteca 'Pillow' (imagens de capa). Rode: python -m pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "posts"
PAGINAS_DIR = ROOT / "paginas"   # páginas fixas em Markdown, no formato dos posts (calendário de obrigações)
VIDEOS_DIR = ROOT / "videos"   # cada vídeo: slug.md (texto), slug.mp4 e slug.jpg (capa), com o mesmo nome
OUT = ROOT / "_site"
STATIC_FILES = ["index.html", "parceiros.html", "styles.css", "blog.css", "site.js"]
# Páginas de serviço: cada uma é uma pasta com index.html (HTML estático), incluída no sitemap.
# O build troca <!-- TOPO --> e <!-- RODAPE --> pelo cabeçalho e pelo rodapé do site. Links internos usam caminho absoluto ("/..."),
# então funcionam na raiz do domínio próprio.
PAGINAS_SERVICO = [
    "contabilidade-simples-nacional",
    "abertura-de-empresa",
    "reforma-tributaria",
    "imposto-de-renda-pessoa-fisica",
    "folha-de-pagamento",
    "controladoria",
    "contabilidade-digital",
    "trocar-de-contador-em-uberaba",
]
# Páginas sobre a empresa: mesmo formato das de serviço, mas fora do menu "Serviços".
PAGINAS_EMPRESA = ["missao-visao-e-valores"]
# Item "A empresa" do menu: submenu no computador, links diretos no celular
MENU_EMPRESA = [("Missão, visão e valores", "/missao-visao-e-valores/"), ("Parceiros", "/parceiros.html")]

SITE_URL = "https://tmcontroladoria.com.br"
SITE_NAME = "TM Controladoria e Soluções Contábeis"
WHATSAPP = "https://wa.me/553433253919"
POSTS_PER_PAGE = 12

# --- Dados da empresa: usados no rodapé, no contato e nos dados estruturados de TODAS as páginas.
RAZAO_SOCIAL = "TM Controladoria e Soluções Contábeis LTDA"
CNPJ = "68.777.202/0001-88"
CRC_EMPRESA = ""        # registro da empresa no CRC/MG; vazio = não aparece no site
# Responsável: aparece na página inicial, em todos os artigos e no rodapé, com a mesma redação do site da AC&FT.
# A categoria profissional acompanha sempre o número do registro.
RESPONSAVEL = "Rogério Lima Teixeira"
RESPONSAVEL_CATEGORIA = "Técnico em Contabilidade"
RESPONSAVEL_CRC = "CRC MG-092937/O"
RUA = "Praça Rui Barbosa, 300, Loja 30"
COMPLEMENTO = "Elvira Shopping, Centro"
CEP = "38010-240"
TELEFONE = "(34) 3325-3919"
TELEFONE_LINK = "tel:+553433253919"
EMAIL = "contabilidade@tmcontroladoria.com.br"
HORARIO = "Segunda a sexta, das 8h às 11h30 e das 13h30 às 18h"
MAPA = "https://www.google.com/maps?cid=9274518811154853924"
INSTAGRAM = "https://www.instagram.com/tm.ccontabilidade/"
LINKEDIN = "https://www.linkedin.com/company/tmcontabilidade/"

# --- Integrações. Vazio = desligado: sem GA4_ID não há medição nem aviso de cookies, e sem
# WEB3FORMS_KEY o formulário não aparece (o do topo, pelo WhatsApp, não depende dela).
GA4_ID = "G-GR2FC4B93C"   # propriedade "Tm controladoria" no Google Analytics
WEB3FORMS_KEY = ""      # chave pública do formulário, criada em web3forms.com
PRIVACIDADE_EM = date(2026, 12, 31)   # data da última revisão da política de privacidade

MSG_PADRAO = "Olá! Vim pelo site da TM e gostaria de conversar."

# Página de serviço: (nome no menu e no rodapé, chamada que entra no meio dos artigos).
SERVICOS = {
    "contabilidade-simples-nacional": ("Simples Nacional",
        "Quer deixar o DAS, a folha e as declarações com quem cuida disso todo mês? Conheça a {a}contabilidade para o Simples Nacional{/a} da TM, em Uberaba ou online."),
    "abertura-de-empresa": ("Abertura de empresa",
        "Vai abrir uma empresa ou passar de MEI para microempresa? Veja como funciona a {a}abertura de empresa com a TM{/a}, em Uberaba ou online."),
    "reforma-tributaria": ("Reforma Tributária",
        "Quer saber o que muda no cadastro, na nota e no preço da sua empresa? Conheça a {a}adequação à Reforma Tributária{/a} feita pela TM."),
    "imposto-de-renda-pessoa-fisica": ("Imposto de Renda",
        "Prefere entregar isso a um contador? Conheça o serviço de {a}Imposto de Renda para pessoa física{/a} da TM, em Uberaba ou online."),
    "folha-de-pagamento": ("Folha de pagamento",
        "Quer admissão, folha, eSocial e rescisão feitos no prazo? Conheça o serviço de {a}folha de pagamento{/a} da TM, em Uberaba ou online."),
    "controladoria": ("Controladoria",
        "Quer ver margem, caixa e resultado da sua empresa em um relatório claro? Conheça a {a}controladoria da TM{/a}, em Uberaba ou online."),
    "contabilidade-digital": ("Contabilidade digital", ""),
    "trocar-de-contador-em-uberaba": ("Trocar de contador",
        "Vai mudar de escritório? Veja como funciona {a}trocar de contador em Uberaba{/a} com a TM e o que assumimos nos primeiros 30 dias."),
}
SERVICO_DA_CATEGORIA = {
    "Simples Nacional": "contabilidade-simples-nacional",
    "Prazos e Agenda": "contabilidade-simples-nacional",
    "MEI": "abertura-de-empresa",
    "Reforma Tributária": "reforma-tributaria",
    "Pessoa Física": "imposto-de-renda-pessoa-fisica",
    "Trabalhista e Folha": "folha-de-pagamento",
    "Gestão e Controladoria": "controladoria",
}
MAX_TITULO, MAX_DESCRICAO = 60, 155
BRT = timezone(timedelta(hours=-3))

# Ícones e imagem de compartilhamento (WhatsApp, LinkedIn, Facebook, Google). Ficam em assets/.
OG_IMAGE = SITE_URL + "/assets/og-image.png"
# Capas por post (capas.py) só para posts a partir desta data; os anteriores usam OG_IMAGE.
CAPAS_A_PARTIR = date(2026, 11, 28)
HEAD_EXTRA = f"""<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/assets/icon-512.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">"""

CATEGORIES = {
    "Reforma Tributária": "reforma-tributaria",
    "Simples Nacional": "simples-nacional",
    "MEI": "mei",
    "Prazos e Agenda": "prazos",
    "Pessoa Física": "pessoa-fisica",
    "Trabalhista e Folha": "trabalhista",
    "Gestão e Controladoria": "gestao",
}

# --- Endereços que mudaram. O antigo vira uma página de redirecionamento e sai de listas, feeds e sitemap;
# os links internos para ele passam a apontar para o novo. Nunca apague um artigo sem pôr o endereço aqui.
CALENDARIO = "calendario-de-obrigacoes"
REDIRECIONAMENTOS = {
    "salario-minimo-2026-impactos": "governo-anuncia-salario-minimo-1743-para-2027-o-que-ajustar-na-folha",
    "consulta-publica-dividendos-imposto-minimo-termina-hoje-13-dezembro": "dividendos-2026-retencao-10-por-cento",
    "quero-retirar-60-mil-de-lucro-em-dezembro-pago-10-por-cento": "dividendos-2026-retencao-10-por-cento",
    "pgdas-d-atualizado-folha-12-meses-fs12": "pgdas-d-passo-a-passo-apuracao-mensal",
    "modulo-receitas-anteriores-pgdas-d-confira-ate-20-dezembro": "pgdas-d-passo-a-passo-apuracao-mensal",
    "pgdas-d-2027-nova-api-1-fevereiro-o-que-o-simples-confere-em-janeiro": "pgdas-d-passo-a-passo-apuracao-mensal",
    "reforma-primeira-semana-de-2027-rotina-de-cinco-dias-ibs-cbs": "reforma-janeiro-e-fevereiro-de-2027-como-usar-os-dois-meses-extras-de-teste",
    "reforma-primeira-nota-de-2027-seis-conferencias-antes-de-emitir": "reforma-janeiro-e-fevereiro-de-2027-como-usar-os-dois-meses-extras-de-teste",
    "reforma-tributaria-plano-30-dias-dezembro-2027": "reforma-janeiro-e-fevereiro-de-2027-como-usar-os-dois-meses-extras-de-teste",
    "reforma-beta-cbs-fecha-14-dezembro-onde-testar-ate-janeiro": "preparar-sistema-emissor-nota-2027-reforma",
    "reforma-apis-apuracao-cbs-darf-o-que-perguntar-ao-fornecedor-do-sistema": "preparar-sistema-emissor-nota-2027-reforma",
    "mei-desenquadrado-por-excesso-em-2026-reenquadramento-automatico-ou-pedido-de-4-a-29-de-janeiro": "mei-excesso-faturamento-2026",
    "cgsn-regime-de-caixa-valores-a-receber-apuracao-dezembro": "regime-caixa-competencia-diferenca",
    "microempresa-dois-funcionarios-prazo-maior-jornada-42-horas-duas-folgas": "fim-da-escala-6x1-vale-desde-16-dezembro-42-horas-o-que-ajustar-na-folha",
    "guia-definitivo-alteracao-do-contrato-social-quando-fazer-quem-precisa-concordar-e-passo-a-passo": "guia-contrato-social-clausulas-alteracao",
    "guia-definitivo-fechamento-do-ano-da-empresa-o-que-conferir-em-janeiro-para-o-balanco-e-as-declaracoes": "fechamento-contabil-fim-de-ano-checklist",
    "reforma-tributaria-fluxo-de-caixa-split-payment-exemplo": "split-payment-como-vai-funcionar",
    "comite-gestor-ibs-ajustes-regulamento-dere": "regulamentos-ibs-cbs-ajustados-publicacao-dezembro-o-que-fazer",
    "lote-residual-restituicao-irpf-2026-consulta-terca-22-pagamento-30-dezembro": "restituicao-ir-lotes-como-consultar",
    "reforma-prazo-de-20-12-passou-como-conferir-sua-opcao-simples-puro-ou-hibrido": "conferir-opcao-simples-ibs-cbs-2027-antes-do-prazo",
    "simples-2027-cancelar-opcao-ate-20-dezembro": "conferir-opcao-simples-ibs-cbs-2027-antes-do-prazo",
    "guia-definitivo-abrir-empresa-passo-a-passo-uberaba": "abrir-empresa-passo-a-passo-uberaba",
    "guia-definitivo-custo-real-de-um-funcionario": "custo-funcionario-clt-calculo",
    "guia-definitivo-receita-bruta-simples-nacional-o-que-conta": "receita-bruta-simples-o-que-entra",
    "guia-definitivo-fluxo-de-caixa-como-montar-e-usar-semana-a-semana": "fluxo-de-caixa-pequena-empresa",
    "guia-definitivo-markup-e-margem-como-formar-preco-de-venda": "formacao-preco-markup",
    "guia-definitivo-o-que-enviar-ao-contador-todo-mes-rotina-fechamento": "guia-definitivo-o-que-enviar-ao-contador-todo-mes",
    "guia-definitivo-orcamento-anual-2027-pequena-empresa": "orcamento-empresarial-2027",
    "bonus-fim-de-ano-plr-ou-gratificacao-encargos": "plr-fim-de-ano-como-pagar-sem-risco",
    "troquei-de-contador-como-fazer-transicao": "guia-definitivo-trocar-de-contador-sem-perder-prazo-nem-documento",
    "senado-aliquota-cbs-2027-prazo-15-dezembro": "senado-fixa-cbs-10-5-por-cento-2027-o-que-muda-no-preco",
}
# Artigos de prazos que já venceram e foram reunidos no calendário.
REDIRECIONAMENTOS.update(dict.fromkeys([
    "agenda-obrigacoes-dezembro-2026",
    "prazos-fiscais-segunda-quinzena-novembro-2026",
    "prazos-23-a-30-novembro-2026-por-perfil",
    "prazos-1-a-15-dezembro-2026",
    "calendario-23-novembro-7-dezembro-caixa",
    "fim-de-semana-antes-do-das-23-novembro",
    "salario-novembro-quinto-dia-util-pagar-ate-4-dezembro",
    "calendario-dezembro-2026-13o-das-feriados",
    "prazos-26-novembro-10-dezembro-2026-checklist",
    "segunda-30-novembro-carne-leao-ganho-capital-outubro",
    "prazos-dezembro-mei-autonomo-aluguel-21-e-31",
    "prazos-7-a-21-dezembro-2026-dia-da-semana",
    "prazos-30-novembro-a-15-dezembro-ordem-de-urgencia",
    "prazos-dezembro-2026-quem-tem-funcionario",
    "prazos-dezembro-semana-a-semana-1-a-21",
    "caixa-de-dezembro-3-pagamentos-grandes-exemplo-semana-a-semana",
    "prazos-semana-do-natal-a-virada-21-dezembro-4-janeiro",
    "terca-15-dezembro-esocial-efd-reinf-quem-entrega-o-que",
    "prazos-a-partir-de-hoje-5-a-21-dezembro-o-que-falta",
    "prazos-semana-7-a-13-de-dezembro-dia-a-dia",
    "prazos-14-a-22-dezembro-quem-faz-o-que-na-empresa",
    "prazos-contagem-regressiva-dias-uteis-ate-23-dezembro",
    "prazos-9-a-23-dezembro-calendario-unico-por-responsavel",
    "prazos-10-a-24-dezembro-2026-consulta-cooperativas-simples-13o",
    "domingo-20-dezembro-o-que-antecipa-sexta-18-e-o-que-passa-segunda-21",
    "prazos-14-a-21-dezembro-qual-guia-pagar-das-darf-dae",
    "prazos-semana-14-a-18-dezembro-roteiro-dia-a-dia",
    "efd-contribuicoes-vence-hoje-presumido-real-proximas-datas-ate-15-janeiro",
    "prazos-18-dezembro-a-15-janeiro-pagamentos-simples-esocial-jornada",
    "prazos-21-dezembro-a-15-janeiro-por-perfil-mei-simples-folha-presumido",
    "prazos-21-a-31-dezembro-semana-do-natal-dia-a-dia",
    "prazos-agenda-receita-carne-leao-dctfweb-vencem-30-12-nao-31",
    "dia-30-12-quem-investe-ou-vendeu-bem-paga-imposto-de-novembro-darf-agenda",
    "prazos-24-dezembro-a-8-janeiro-checklist-de-caixa-natal-e-virada",
    "prazos-recesso-fim-de-ano-o-que-deixar-pago-e-conferido-antes-de-fechar",
], CALENDARIO))
# Artigos de prazos ainda válidos: no dia seguinte a cada data, o endereço passa sozinho a levar ao calendário.
# Vencimento novo entra na página do calendário, nunca em artigo: o build recusa post novo de "Prazos e Agenda".
PRAZOS_ATE = {
    "prazos-4-a-29-janeiro-2027-folha-das-opcao-simples": date(2027, 1, 29),
    "prazos-agenda-de-janeiro-de-2027-ja-saiu-15-20-e-29-o-que-a-receita-marcou-para-sua-empresa": date(2027, 1, 29),
    "prazos-lucro-presumido-ultima-quota-do-3o-trimestre-em-30-12-e-primeira-do-4o-em-janeiro": date(2027, 3, 31),
    "prazos-encerrar-empresa-dezembro-defis-dasn-ecd-ecf-janeiro-marco": date(2027, 3, 31),
    "prazos-primeiro-trimestre-2027-feriados-e-fins-de-semana-no-das-e-na-folha": date(2027, 3, 31),
    "prazos-calendario-da-reforma-de-1-de-janeiro-a-16-de-abril-de-2027-com-dia-da-semana": date(2027, 4, 16),
    "obrigacoes-anuais-inicio-2027-calendario": date(2027, 7, 30),
}
SEM_PRAZOS_NOVOS_DESDE = date(2027, 1, 1)
# Frases que só fazem sentido no dia em que o artigo sai: o build recusa em artigo novo. O leitor chega meses depois.
SEM_FRASE_DE_UM_DIA_DESDE = date(2027, 1, 1)
FRASE_DE_UM_DIA = re.compile(
    r"\b(?:n?est[ae]|ness[ae]|no último|na última|no próximo|na próxima) "
    r"(?:(?:domingo|sábado|semana|fim de semana|fim de ano)\b"
    r"|(?:segunda|terça|quarta|quinta|sexta)(?=-feira|\s*[,.;:()]|\s+(?:\d|à|de manhã)|\s*$))"
    r"|\bsemana (?:passada|que vem)\b|\b(?:ano|mês) que vem\b|\b(?:ante)?ontem\b"
    r"|\bacab(?:a|ou) de (?:sair|ser publicad[ao]|ser anunciad[ao]|entrar em vigor)\b", re.I)
REQUIRED = ["titulo", "resumo", "data", "categoria", "fontes"]
# Avisos de mudança de regra, mostrados no início do artigo (campo `aviso` do post).
AVISOS = {
    "cbs-marco": ('<strong>Atualização de 1º/01/2027:</strong> a cobrança de CBS, IBS e Imposto Seletivo foi adiada de '
                  'janeiro para <strong>1º de março de 2027</strong>. Até 28/02, PIS, Cofins e IPI seguem como hoje, e a '
                  'CBS e o IBS aparecem na nota só como teste. O novo prazo vem de acordo homologado no STF, que ainda '
                  'será julgado pelo Plenário. Onde este texto falar em janeiro ou no início de 2027, '
                  'considere a nova data. No destaque em nota, a alíquota da CBS é de 10,4% e a do IBS, de 0,1%, antes de reduções. '
                  '<a href="/blog/cbs-e-ibs-so-comecam-a-ser-cobrados-em-1-de-marco-de-2027-comunicado-receita-cgibs/">'
                  'Entenda o adiamento</a>.'),
    "mei-2027": ('<strong>Atualização de 29/12/2026:</strong> o limite do MEI sobe para <strong>R$ 110 mil em 2027</strong> '
                 'e R$ 140 mil a partir de 2028 (Lei Complementar nº 238/2026). Para o faturamento de 2026, vale o limite '
                 'de R$ 81 mil. <a href="/blog/mei-excesso-faturamento-2026/">'
                 'Veja quem passou do limite e pode continuar MEI</a>.'),
}
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]


# --------------------------------------------------------------------------- #
# Modelo e leitura dos posts
# --------------------------------------------------------------------------- #
@dataclass
class Post:
    slug: str
    titulo: str
    resumo: str
    data: date
    categoria: str
    fontes: list[str]
    html: str
    palavras: int
    atualizado: date | None = None
    tags: list[str] = field(default_factory=list)
    autor: str = "Equipe TM Controladoria"
    rascunho: bool = False
    grafico: list[tuple[str, float]] = field(default_factory=list)
    grafico_centro: str = ""
    titulo_seo: str = ""
    descricao: str = ""
    servico: str = ""
    aviso: str = ""

    @property
    def tag_title(self) -> str:
        """Tag <title>, com até 60 caracteres. O H1 continua com o título completo."""
        return f"{self.titulo_seo or encurtar(self.titulo, MAX_TITULO - 5)} | TM"

    @property
    def meta_descricao(self) -> str:
        return self.descricao or encurtar_frases(self.resumo, MAX_DESCRICAO)

    @property
    def url(self) -> str:
        return f"/blog/{self.slug}/"

    @property
    def cat_slug(self) -> str:
        return CATEGORIES[self.categoria]

    @property
    def tem_capa(self) -> bool:
        return self.data >= CAPAS_A_PARTIR and self.slug != CALENDARIO

    @property
    def leitura(self) -> int:
        return max(1, round(self.palavras / 200))


def encurtar(texto: str, limite: int) -> str:
    """Corta em palavra inteira, sem deixar pontuação solta no fim."""
    if len(texto) <= limite:
        return texto
    return texto[:limite - 2].rsplit(" ", 1)[0].rstrip(" ,;:.(") + "..."


def encurtar_frases(texto: str, limite: int) -> str:
    """Mantém as primeiras frases inteiras que cabem no limite."""
    saida = ""
    for frase in re.split(r"(?<=[.?!])\s+", texto):
        if len(f"{saida} {frase}".strip()) > limite:
            break
        saida = f"{saida} {frase}".strip()
    return saida if len(saida) >= 70 or saida == texto else encurtar(texto, limite)


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_front_matter(raw: str, path: Path) -> tuple[dict, str]:
    """Front matter simples: 'chave: valor' e listas com '  - item'."""
    if not raw.startswith("---"):
        raise ValueError(f"{path.name}: o arquivo precisa começar com '---'")
    _, fm, body = raw.split("---", 2)
    meta: dict = {}
    key = None
    for line in fm.strip().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s+-\s+(.*)$", line)
        if m and key:
            meta.setdefault(key, [])
            if not isinstance(meta[key], list):
                raise ValueError(f"{path.name}: '{key}' mistura valor e lista")
            meta[key].append(unquote(m.group(1)))
            continue
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"{path.name}: linha inválida no cabeçalho: {line!r}")
        key, value = m.group(1), m.group(2).strip()
        if value.startswith("[") and value.endswith("]"):
            meta[key] = [unquote(v) for v in value[1:-1].split(",") if v.strip()]
        elif value:
            meta[key] = unquote(value)
    return meta, body


def parse_grafico(itens, path: Path) -> list[tuple[str, float]]:
    """Campo opcional 'grafico': linhas 'Rótulo | valor' (2 a 5 fatias), para a imagem do Instagram."""
    if not itens:
        return []
    if not isinstance(itens, list) or not 2 <= len(itens) <= 5:
        raise ValueError(f"{path.name}: 'grafico' precisa de 2 a 5 linhas 'Rótulo | valor'")
    fatias = []
    for item in itens:
        rotulo, _, valor = item.rpartition("|")
        try:
            numero = float(valor.strip().replace(".", "").replace(",", "."))
        except ValueError:
            numero = -1
        if not rotulo.strip() or numero <= 0:
            raise ValueError(f"{path.name}: linha inválida em 'grafico': {item!r} (use 'Rótulo | 36000')")
        fatias.append((rotulo.strip(), numero))
    return fatias


def unquote(v: str) -> str:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse_date(v: str, path: Path, campo: str) -> date:
    try:
        return date.fromisoformat(v)
    except ValueError:
        raise ValueError(f"{path.name}: '{campo}' deve estar no formato AAAA-MM-DD (recebi {v!r})")


def render_markdown(body: str) -> str:
    md = markdown.Markdown(
        extensions=["extra", "sane_lists", "toc"],
        extension_configs={"toc": {"slugify": lambda v, sep: slugify(v), "permalink": False}},
    )
    out = md.convert(body)
    # links externos abrem em nova aba
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', out)
    # tabelas roláveis no celular
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return out


def load_posts(incluir_rascunhos: bool, pasta: Path = POSTS_DIR) -> list[Post]:
    hoje = datetime.now(BRT).date()
    posts, slugs, erros = [], set(), []
    for path in sorted(pasta.glob("*.md")):
        try:
            raw = path.read_text(encoding="utf-8")
            linhas = [str(i) for i, l in enumerate(raw.splitlines(), 1) if "—" in l or "–" in l]
            if linhas:
                raise ValueError(f"{path.name}: travessão (— ou –) nas linhas {', '.join(linhas)}. "
                                 "Reescreva com vírgula, dois-pontos, parênteses ou ponto final.")
            meta, body = parse_front_matter(raw, path)
            faltando = [k for k in REQUIRED if not meta.get(k)]
            if faltando:
                raise ValueError(f"{path.name}: faltam os campos {', '.join(faltando)}")
            if meta["categoria"] not in CATEGORIES:
                raise ValueError(f"{path.name}: categoria '{meta['categoria']}' não existe. "
                                 f"Use uma de: {', '.join(CATEGORIES)}")
            if (meta["categoria"] == "Prazos e Agenda" and pasta == POSTS_DIR
                    and parse_date(meta["data"], path, "data") >= SEM_PRAZOS_NOVOS_DESDE):
                raise ValueError(f"{path.name}: vencimento não vira mais artigo. Atualize a página "
                                 f"paginas/*-{CALENDARIO}.md (campo 'atualizado') e escolha outro tema")
            if pasta == POSTS_DIR and parse_date(meta["data"], path, "data") >= SEM_FRASE_DE_UM_DIA_DESDE:
                texto = "\n".join([meta["titulo"], meta["resumo"], meta.get("titulo_seo", ""), meta.get("descricao", ""), body])
                presas = sorted({m.group(0) for m in FRASE_DE_UM_DIA.finditer(texto)})
                if presas:
                    raise ValueError(f"{path.name}: frase presa a um dia ({'; '.join(presas)}). Use a data completa, "
                                     "como 'em 20 de dezembro de 2026', ou uma frase que continue certa daqui a um ano")
            if not isinstance(meta["fontes"], list):
                meta["fontes"] = [meta["fontes"]]
            slug = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
            slug = slugify(slug)
            if slug in slugs:
                raise ValueError(f"{path.name}: slug '{slug}' repetido")
            slugs.add(slug)
            if slug in REDIRECIONAMENTOS or (slug == CALENDARIO and pasta == POSTS_DIR):
                raise ValueError(f"{path.name}: o endereço '{slug}' já é usado por outra página")
            if len(meta.get("titulo_seo", "")) > MAX_TITULO - 5:
                raise ValueError(f"{path.name}: 'titulo_seo' tem {len(meta['titulo_seo'])} caracteres "
                                 f"(máximo {MAX_TITULO - 5}; o build acrescenta ' | TM')")
            if len(meta.get("descricao", "")) > MAX_DESCRICAO:
                raise ValueError(f"{path.name}: 'descricao' passa de {MAX_DESCRICAO} caracteres")
            if meta.get("servico") and meta["servico"] not in SERVICOS:
                raise ValueError(f"{path.name}: serviço '{meta['servico']}' não existe. Use um de: {', '.join(SERVICOS)}")
            if meta.get("aviso") and meta["aviso"] not in AVISOS:
                raise ValueError(f"{path.name}: aviso '{meta['aviso']}' não existe. Use um de: {', '.join(AVISOS)}")
            post = Post(
                slug=slug,
                titulo=meta["titulo"],
                resumo=meta["resumo"],
                data=parse_date(meta["data"], path, "data"),
                atualizado=parse_date(meta["atualizado"], path, "atualizado") if meta.get("atualizado") else None,
                categoria=meta["categoria"],
                fontes=meta["fontes"],
                tags=meta.get("tags", []) if isinstance(meta.get("tags", []), list) else [meta["tags"]],
                autor=meta.get("autor", "Equipe TM Controladoria"),
                rascunho=str(meta.get("rascunho", "false")).lower() in ("true", "sim", "1"),
                grafico=parse_grafico(meta.get("grafico", []), path),
                grafico_centro=meta.get("grafico_centro", ""),
                titulo_seo=meta.get("titulo_seo", ""),
                descricao=meta.get("descricao", ""),
                servico=meta.get("servico") or SERVICO_DA_CATEGORIA[meta["categoria"]],
                aviso=meta.get("aviso", ""),
                html=render_markdown(body),
                palavras=len(re.findall(r"\w+", body)),
            )
        except ValueError as e:
            erros.append(str(e))
            continue
        if not incluir_rascunhos and (post.rascunho or post.data > hoje):
            continue
        posts.append(post)
    if erros:
        sys.exit("Erros nos posts:\n  - " + "\n  - ".join(erros))
    posts.sort(key=lambda p: (p.data, p.slug), reverse=True)
    return posts


# --------------------------------------------------------------------------- #
# Templates
# --------------------------------------------------------------------------- #
e = html.escape


def data_br(d: date) -> str:
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def data_curta(d: date) -> str:
    return f"{d.day:02d} {MESES[d.month - 1][:3]} {d.year}"


def link_wa(msg: str = MSG_PADRAO) -> str:
    return f"{WHATSAPP}?text={e(quote_wa(msg))}"


def endereco_html() -> str:
    return f"{RUA}<br>{COMPLEMENTO}<br>Uberaba/MG, CEP {CEP}"


def header(wa: str, ativo: str = "") -> str:
    """Cabeçalho de todas as páginas. wa: link do WhatsApp com a mensagem da página."""
    servicos = "\n".join(f'            <li><a href="/{s}/">{nome}</a></li>' for s, (nome, _) in SERVICOS.items())
    def item(rotulo: str, href: str) -> str:
        cls = ' class="is-active"' if ativo == href else ""
        return f'      <li><a href="{href}"{cls}>{rotulo}</a></li>'
    empresa = "\n".join("      " + item(nome, href) for nome, href in MENU_EMPRESA)
    empresa_celular = "\n".join(item(nome, href).replace("<li>", '<li class="nav-only-mobile">') for nome, href in MENU_EMPRESA)
    na_empresa = ' class="is-active"' if ativo in [href for _, href in MENU_EMPRESA] else ""
    return f"""<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="/" aria-label="{SITE_NAME}"><span class="brand-mark">TM<span>.</span></span><span class="brand-name">Controladoria e<br>Soluções Contábeis</span></a>
    <button class="nav-toggle" id="navToggle" aria-label="Abrir menu" aria-expanded="false">☰</button>
    <ul class="nav-links" id="navLinks">
      <li>
        <details class="nav-sub">
          <summary>Serviços</summary>
          <ul>
{servicos}
          </ul>
        </details>
      </li>
{item("Reforma Tributária", "/reforma-tributaria/")}
{item("Pessoa Física", "/imposto-de-renda-pessoa-fisica/")}
{item("Blog", "/blog/")}
{item("Vídeos", "/videos/") if any(VIDEOS_DIR.glob("*.md")) else ""}
      <li class="nav-only-desktop">
        <details class="nav-sub">
          <summary{na_empresa}>A empresa</summary>
          <ul>
{empresa}
          </ul>
        </details>
      </li>
{empresa_celular}
      <li class="nav-only-mobile"><a href="/#contato">Contato</a></li>
      <li class="nav-only-mobile nav-menu-cta"><a class="btn btn--gold" href="{wa}" target="_blank" rel="noopener">Falar no WhatsApp</a></li>
    </ul>
    <div class="nav-cta">
      <a class="btn btn--ghost" href="/#contato">Contato</a>
      <a class="btn btn--gold" href="{wa}" target="_blank" rel="noopener">Fale conosco</a>
    </div>
  </div>
</header>"""


def responsavel_ld() -> dict:
    """O responsável nos dados estruturados."""
    return {"@type": "Person", "name": RESPONSAVEL, "jobTitle": RESPONSAVEL_CATEGORIA,
            "worksFor": {"@type": "AccountingService", "name": SITE_NAME, "url": SITE_URL + "/"},
            "hasCredential": {"@type": "EducationalOccupationalCredential", "name": RESPONSAVEL_CRC,
                              "credentialCategory": "Registro profissional",
                              "recognizedBy": {"@type": "Organization",
                                               "name": "Conselho Regional de Contabilidade de Minas Gerais"}}}


def bloco_responsavel() -> str:
    """Responsável na página inicial (marcador <!-- RESPONSAVEL -->)."""
    return (f'<p class="responsavel"><span>Responsável</span><strong>{e(RESPONSAVEL)}</strong>'
            f'<span>{e(RESPONSAVEL_CATEGORIA)}, <span class="crc">{e(RESPONSAVEL_CRC)}</span></span></p>')


def footer(wa: str) -> str:
    """Rodapé, botão fixo do WhatsApp e script de todas as páginas."""
    cats = "\n".join(f'          <li><a href="/blog/categoria/{s}/">{e(c)}</a></li>' for c, s in CATEGORIES.items())
    servicos = "\n".join(f'          <li><a href="/{s}/">{nome}</a></li>' for s, (nome, _) in SERVICOS.items())
    crc = f" · {e(CRC_EMPRESA)}" if CRC_EMPRESA else ""
    cookies = '<button type="button" data-cookies>Preferências de cookies</button>' if GA4_ID else ""
    ga = f' data-ga="{e(GA4_ID)}"' if GA4_ID else ""
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid footer-grid--4">
      <div>
        <a class="brand brand--footer" href="/" aria-label="{SITE_NAME}"><span class="brand-mark">TM<span>.</span></span><span class="brand-name">Controladoria e<br>Soluções Contábeis</span></a>
        <p style="margin-top:14px;max-width:38ch">Contabilidade, controladoria e assessoria tributária para empresas e pessoas físicas em Uberaba/MG.</p>
        <p class="footer-dados">{RAZAO_SOCIAL}<br>CNPJ {CNPJ}{crc}<br>Responsável: {RESPONSAVEL}, {RESPONSAVEL_CATEGORIA}, <span class="crc">{RESPONSAVEL_CRC}</span></p>
      </div>
      <div>
        <h4>Serviços</h4>
        <ul>
{servicos}
        </ul>
      </div>
      <div>
        <h4>Blog</h4>
        <ul>
          <li><a href="/blog/{CALENDARIO}/">Calendário de obrigações</a></li>
{cats}
        </ul>
      </div>
      <div>
        <h4>Contato</h4>
        <ul>
          <li><a href="{TELEFONE_LINK}">{TELEFONE}</a></li>
          <li><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPA}" target="_blank" rel="noopener">{endereco_html()}</a></li>
          <li>{HORARIO}</li>
          <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© {datetime.now(BRT).year} {RAZAO_SOCIAL}. Todos os direitos reservados.</span>
      <span><a href="/#sobre">A empresa</a><a href="/missao-visao-e-valores/">Missão, visão e valores</a><a href="/feed.xml">RSS do blog</a><a href="/politica-de-privacidade/">Política de privacidade</a>{cookies}</span>
    </div>
  </div>
</footer>

<a class="wa" href="{wa}" target="_blank" rel="noopener" aria-label="Fale no WhatsApp">✆ <span>Fale no WhatsApp</span></a>

<script src="/site.js"{ga}></script>"""


def dados_empresa() -> str:
    """Dados estruturados da página inicial (AccountingService e WebSite)."""
    cidades = ["Uberaba", "Uberlândia", "Araguari", "Araxá"]
    turnos = [("08:00", "11:30"), ("13:30", "18:00")]
    empresa = {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": RAZAO_SOCIAL,
        "url": SITE_URL + "/",
        "image": OG_IMAGE,
        "logo": SITE_URL + "/assets/icon-512.png",
        "telephone": TELEFONE_LINK.removeprefix("tel:"),
        "email": EMAIL,
        "taxID": CNPJ,
        "address": {"@type": "PostalAddress", "streetAddress": f"{RUA}, {COMPLEMENTO}", "addressLocality": "Uberaba",
                    "addressRegion": "MG", "postalCode": CEP, "addressCountry": "BR"},
        "geo": {"@type": "GeoCoordinates", "latitude": -19.7501, "longitude": -47.9365},
        "hasMap": MAPA,
        "sameAs": [INSTAGRAM, LINKEDIN],
        "employee": responsavel_ld(),
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "opens": a, "closes": f,
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]} for a, f in turnos],
        "areaServed": [{"@type": "City", "name": c} for c in cidades] + [
            {"@type": "AdministrativeArea", "name": "Triângulo Mineiro"}, {"@type": "Country", "name": "Brasil"}],
        "knowsAbout": ["Simples Nacional", "Reforma Tributária", "CBS e IBS", "Imposto de Renda",
                       "Folha de pagamento", "Contabilidade digital"],
        "description": "Contabilidade para empresas do Simples Nacional, adequação de CNPJ à Reforma Tributária "
                       "(CBS e IBS) e assessoria a pessoas físicas, em Uberaba-MG e, de forma digital, em todo o Brasil.",
    }
    site = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "TM Controladoria",
        "alternateName": ["TM Contabilidade", "TM Controladoria e Soluções Contábeis"],
        "url": SITE_URL + "/",
    }
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n</script>'
                     for d in (empresa, site))


# Dúvidas da página inicial: a lista gera o texto visível e os dados estruturados (FAQPage).
DUVIDAS_HOME = [
    ("Onde fica o escritório da TM em Uberaba?",
     f"Na {RUA}, {COMPLEMENTO}, CEP {CEP}. O atendimento é de {HORARIO[0].lower() + HORARIO[1:]}. "
     f'Para combinar uma conversa, ligue ou mande mensagem para <a href="{TELEFONE_LINK}">{TELEFONE}</a>.'),
    ("Preciso ir até o escritório para ser cliente?",
     "Não. Quem está em Uberaba pode vir conversar pessoalmente, e quem prefere resolve tudo pelo WhatsApp e por envio "
     'de arquivos. As guias e os relatórios também chegam de forma digital. Veja como funciona a '
     '<a href="/contabilidade-digital/">contabilidade digital</a>.'),
    ("Quanto custa um contador em Uberaba?",
     "Depende do regime tributário, do número de notas, da quantidade de funcionários, da atividade e dos serviços além da "
     "rotina, como controladoria. Por isso a TM só passa valor depois de conhecer a empresa. Ao comparar propostas, "
     "olhe o que está incluído em cada uma, não só a mensalidade."),
    ("Já tenho contador. Dá para trocar sem perder prazo?",
     "Dá, desde que a passagem tenha data e responsável. O ideal é começar no primeiro dia de um mês, pedir os documentos "
     "por escrito e trocar a autorização de acesso na Receita. A ordem completa está em "
     '<a href="/trocar-de-contador-em-uberaba/">trocar de contador em Uberaba</a>.'),
    ("A TM atende pessoa física ou só empresas?",
     "Atende os dois. Para pessoa física, o serviço vai da declaração anual ao carnê-leão de quem recebe aluguel ou "
     'trabalha por conta própria. Veja <a href="/imposto-de-renda-pessoa-fisica/">Imposto de Renda para pessoa física</a>.'),
]


def duvidas_home() -> str:
    itens = "\n".join(f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{r}</p>\n    </div>' for q, r in DUVIDAS_HOME)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", r)}}
        for q, r in DUVIDAS_HOME]}
    return f'{itens}\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'


def visita_home() -> str:
    """Endereço, horário e mapa. O mapa do Google só é carregado quando aparece na tela (site.js)."""
    return f"""<div class="visita">
      <div class="visita-dados">
        <h3>Visite o escritório</h3>
        <p><b>Endereço</b><br>{endereco_html()}</p>
        <p><b>Horário</b><br>{HORARIO}</p>
        <p><b>Telefone e WhatsApp</b><br><a href="{TELEFONE_LINK}">{TELEFONE}</a></p>
        <a class="card-link" href="{MAPA}" target="_blank" rel="noopener">Ver rota no Google Maps</a>
      </div>
      <div class="visita-mapa" data-mapa="{MAPA}&amp;hl=pt-BR&amp;output=embed"><a href="{MAPA}" target="_blank" rel="noopener">Abrir o mapa do escritório</a></div>
    </div>"""


def pedido_whatsapp() -> str:
    """Formulário do topo da página inicial: o site.js monta a mensagem e abre o WhatsApp da pessoa.
    Nada é gravado nem enviado pelo site. Sem JavaScript, abre o WhatsApp só com o campo da mensagem."""
    return f"""<form class="form-topo" data-whatsapp="{WHATSAPP}" action="{WHATSAPP}" method="GET" target="_blank">
        <label for="t-nome">Nome</label>
        <input id="t-nome" data-campo="nome" autocomplete="name" maxlength="80" required>
        <label for="t-emp">Empresa <span>(se tiver)</span></label>
        <input id="t-emp" data-campo="empresa" autocomplete="organization" maxlength="100">
        <label for="t-msg">O que você precisa?</label>
        <textarea id="t-msg" name="text" data-campo="mensagem" rows="2" maxlength="600" required></textarea>
        <button type="submit" class="btn btn--green">Solicitar pelo WhatsApp</button>
        <p class="form-topo-nota">O WhatsApp abre com a mensagem pronta. É só tocar em enviar.</p>
      </form>"""


def formulario() -> str:
    if not WEB3FORMS_KEY:
        return ""
    return f"""<form class="form-diag" id="diagnostico" data-form action="https://api.web3forms.com/submit" method="POST">
      <h3>Solicite o diagnóstico tributário</h3>
      <p style="margin:0;color:var(--slate)">Conte o básico da sua empresa. Respondemos pelo WhatsApp que você informar.</p>
      <input type="hidden" name="access_key" value="{e(WEB3FORMS_KEY)}">
      <input type="hidden" name="subject" value="Pedido de diagnóstico pelo site">
      <input type="hidden" name="from_name" value="Site TM Controladoria">
      <input type="checkbox" name="botcheck" class="form-mel" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="form-campos">
        <div><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
        <div><label for="f-wa">WhatsApp</label><input id="f-wa" name="whatsapp" type="tel" autocomplete="tel" inputmode="tel" placeholder="(34) 90000-0000" required></div>
        <div class="largo"><label for="f-emp">Empresa</label><input id="f-emp" name="empresa" autocomplete="organization"></div>
        <div class="largo"><label for="f-msg">Mensagem</label><textarea id="f-msg" name="mensagem" rows="4" required></textarea></div>
      </div>
      <p class="form-nota">Usamos esses dados só para responder ao seu pedido. Veja a <a href="/politica-de-privacidade/">política de privacidade</a>.</p>
      <button type="submit" class="btn btn--green">Enviar pedido</button>
      <p class="form-aviso" role="status"></p>
    </form>"""


def montar_estatica(conteudo: str, ativo: str = "") -> str:
    """Páginas em HTML estático: põe topo, rodapé, endereço, formulário e dados da empresa."""
    m = re.search(re.escape(WHATSAPP) + r'\?text=[^"]+', conteudo)
    wa = m.group(0) if m else link_wa()
    trocas = {"<!-- TOPO -->": header(wa, ativo), "<!-- RODAPE -->": footer(wa), "<!-- ENDERECO -->": endereco_html(),
              "<!-- FORMULARIO -->": formulario(), "<!-- DADOS:EMPRESA -->": dados_empresa(), "<!-- RESPONSAVEL -->": bloco_responsavel(),
              "<!-- PEDIDO-WHATSAPP -->": pedido_whatsapp(), "<!-- VISITA -->": visita_home(), "<!-- DUVIDAS -->": duvidas_home()}
    for marca, novo in trocas.items():
        conteudo = conteudo.replace(marca, novo)
    if not WEB3FORMS_KEY:
        conteudo = conteudo.replace('href="#diagnostico"', 'href="#contato"')
    return conteudo


def page(*, title: str, description: str, path: str, body: str, og_type: str = "website",
         extra_head: str = "", og_image: str = OG_IMAGE, og_image_alt: str = SITE_NAME,
         og_title: str = "", wa: str = "", ativo: str = "/blog/", indexar: bool = True) -> str:
    url = SITE_URL + path
    wa = wa or link_wa()
    canonical = f'<link rel="canonical" href="{url}">' if indexar else '<meta name="robots" content="noindex">'
    italico = ('<link rel="preload" href="/assets/fontes/playfair-italico.woff2" as="font" type="font/woff2" crossorigin>\n'
               if "<em>" in body.split("</h1>")[0] else "")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#1D5C3A">
{canonical}
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_image_alt)}">
{HEAD_EXTRA}
<link rel="alternate" type="application/rss+xml" title="Blog TM Controladoria" href="/feed.xml">
<link rel="preload" href="/assets/fontes/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fontes/playfair.woff2" as="font" type="font/woff2" crossorigin>
{italico}<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/blog.css">
{extra_head}
</head>
<body>

{header(wa, ativo)}

{body}

{footer(wa)}
</body>
</html>
"""


def post_card(p: Post) -> str:
    return f"""<article class="post-card">
  <a href="{p.url}">
    <span class="post-cat">{e(p.categoria)}</span>
    <h3>{e(p.titulo)}</h3>
    <p>{e(p.resumo)}</p>
    <span class="post-meta">{data_curta(p.data)} · {p.leitura} min de leitura</span>
  </a>
</article>"""


def chips(ativa: str | None, contagem: dict[str, int]) -> str:
    items = [f'<a class="chip{" is-active" if ativa is None else ""}" href="/blog/">Todos</a>']
    for c, s in CATEGORIES.items():
        if contagem.get(c):
            cls = " is-active" if ativa == c else ""
            items.append(f'<a class="chip{cls}" href="/blog/categoria/{s}/">{e(c)} <small>{contagem[c]}</small></a>')
    return '<nav class="chips" aria-label="Categorias">' + "".join(items) + "</nav>"


def pagination(base: str, atual: int, total: int) -> str:
    if total <= 1:
        return ""
    def href(n: int) -> str:
        return base if n == 1 else f"{base}pagina/{n}/"
    partes = []
    if atual > 1:
        partes.append(f'<a href="{href(atual - 1)}">← Anteriores</a>')
    partes.append(f"<span>Página {atual} de {total}</span>")
    if atual < total:
        partes.append(f'<a href="{href(atual + 1)}">Mais antigos →</a>')
    return '<nav class="pagination">' + "".join(partes) + "</nav>"


def listing_pages(posts: list[Post], base: str, titulo: str, subtitulo: str,
                  ativa: str | None, contagem: dict[str, int]) -> dict[str, str]:
    pages = {}
    total = max(1, -(-len(posts) // POSTS_PER_PAGE))
    for n in range(1, total + 1):
        lote = posts[(n - 1) * POSTS_PER_PAGE: n * POSTS_PER_PAGE]
        destaque = ""
        if n == 1 and lote and ativa is None:
            d, lote = lote[0], lote[1:]
            destaque = f"""<a class="post-featured" href="{d.url}">
      <span class="post-cat">{e(d.categoria)} · mais recente</span>
      <h2>{e(d.titulo)}</h2>
      <p>{e(d.resumo)}</p>
      <span class="post-meta">{data_curta(d.data)} · {d.leitura} min de leitura</span>
    </a>"""
        cards = "\n".join(post_card(p) for p in lote)
        vazio = '<p class="lead">Nenhum artigo publicado ainda.</p>' if not posts else ""
        path = base if n == 1 else f"{base}pagina/{n}/"
        sufixo = "" if n == 1 else f" (página {n})"
        body = f"""<section class="hero hero--blog">
  <div class="wrap">
    <span class="eyebrow">Blog TM Controladoria</span>
    <h1>{titulo}</h1>
    <p class="lead lead--light">{subtitulo}</p>
  </div>
</section>

<section class="section section--blog">
  <div class="wrap">
    {chips(ativa, contagem)}
    <p class="blog-atalho"><a href="/blog/{CALENDARIO}/">Calendário de obrigações de 2027, mês a mês</a></p>
    {destaque}
    <div class="post-grid">
{cards}
    </div>
    {vazio}
    {pagination(base, n, total)}
  </div>
</section>"""
        titulo_txt = re.sub(r"<[^>]+>", "", titulo)
        pages[path] = page(title=f"{titulo_txt}{sufixo} | Blog TM", description=re.sub(r"<[^>]+>", "", subtitulo),
                           path=path, body=body)
    return pages


def com_link_de_servico(p: Post) -> str:
    """Põe a chamada para a página de serviço na primeira metade do artigo, antes de um subtítulo."""
    chamada = SERVICOS[p.servico][1].replace("{a}", f'<a href="/{p.servico}/">').replace("{/a}", "</a>")
    if not chamada:
        return p.html
    pos = [m.start() for m in re.finditer(r"<h2", p.html) if 0 < m.start() < len(p.html) * 0.45]
    corte = pos[min(1, len(pos) - 1)] if pos else p.html.find("</p>") + 4
    return f'{p.html[:corte]}\n<p class="svc-inline">{chamada}</p>\n{p.html[corte:]}'


def post_page(p: Post, relacionados: list[Post]) -> str:
    fontes = "\n".join(f"<li>{fonte_html(f)}</li>" for f in p.fontes)
    rel = ""
    if relacionados:
        rel = f"""<section class="section section--tight soft">
  <div class="wrap">
    <h2 class="related-title">Leia também</h2>
    <div class="post-grid">
{chr(10).join(post_card(r) for r in relacionados)}
    </div>
  </div>
</section>"""
    atualizado = (f' · atualizado em <time datetime="{p.atualizado.isoformat()}">{data_br(p.atualizado)}</time>'
                  if p.atualizado else "")
    aviso = f'<p class="post-aviso">{AVISOS[p.aviso]}</p>\n' if p.aviso else ""
    tags = ""
    if p.tags:
        tags = '<ul class="post-tags">' + "".join(f"<li>{e(t)}</li>" for t in p.tags) + "</ul>"
    imagem = SITE_URL + p.url + "capa.jpg" if p.tem_capa else OG_IMAGE
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p.titulo,
        "description": p.resumo,
        "datePublished": p.data.isoformat(),
        "dateModified": (p.atualizado or p.data).isoformat(),
        "inLanguage": "pt-BR",
        "mainEntityOfPage": SITE_URL + p.url,
        "articleSection": p.categoria,
        "keywords": ", ".join(p.tags),
        "author": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
        "accountablePerson": responsavel_ld(),
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL,
                      "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/icon-512.png"}},
        "image": imagem,
    }
    extra = (f'<meta property="article:published_time" content="{p.data.isoformat()}">\n'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    wa = link_wa(f"Olá! Li o artigo “{p.titulo}” no blog e gostaria de conversar.")
    body = f"""<section class="hero hero--post">
  <div class="wrap wrap--post">
    <nav class="breadcrumb" aria-label="Você está em"><a href="/">Início</a> / <a href="/blog/">Blog</a> / <a href="/blog/categoria/{p.cat_slug}/">{e(p.categoria)}</a></nav>
    <h1>{e(p.titulo)}</h1>
    <p class="lead lead--light">{e(p.resumo)}</p>
    <p class="post-byline">{e(p.autor)} · <time datetime="{p.data.isoformat()}">{data_br(p.data)}</time>{atualizado} · {p.leitura} min de leitura</p>
    <p class="post-responsavel">Responsável: {e(RESPONSAVEL)}, {e(RESPONSAVEL_CATEGORIA)}, <span class="crc">{e(RESPONSAVEL_CRC)}</span></p>
  </div>
</section>

<article class="section section--post">
  <div class="wrap wrap--post">
    <div class="prose">
{aviso}{com_link_de_servico(p)}
    </div>
    {tags}

    <aside class="post-sources">
      <h2>Fontes e legislação</h2>
      <ul>
{fontes}
      </ul>
      <p class="post-disclaimer">Conteúdo informativo, atualizado na data de publicação. Regras tributárias mudam com frequência e cada caso tem particularidades. Antes de decidir, fale com um contador.</p>
    </aside>

    <div class="post-cta">
      <h2>Quer saber como isso afeta a sua empresa?</h2>
      <p>Conte a sua situação. A gente analisa e diz o que faria, sem proposta genérica.</p>
      <div class="cta-actions">
        <a class="btn btn--gold" href="{wa}" target="_blank" rel="noopener">Falar no WhatsApp</a>
        <a class="btn btn--ghost" href="/{p.servico}/">Conhecer o serviço</a>
      </div>
    </div>
  </div>
</article>

{rel}"""
    return page(title=p.tag_title, og_title=f"{p.titulo} | {SITE_NAME}", description=p.meta_descricao, path=p.url, wa=wa,
                body=body, og_type="article", extra_head=extra,
                og_image=imagem, og_image_alt=p.titulo if p.tem_capa else SITE_NAME)


def quote_wa(text: str) -> str:
    from urllib.parse import quote
    return quote(text)


def fonte_html(f: str) -> str:
    """'Descrição | https://url' vira link; sem URL vira texto."""
    if "|" in f:
        desc, url = (x.strip() for x in f.rsplit("|", 1))
        if url.startswith("http"):
            return f'<a href="{e(url)}" target="_blank" rel="noopener">{e(desc)}</a>'
    return e(f)


def load_videos(incluir_rascunhos: bool) -> list[dict]:
    hoje, videos, erros = datetime.now(BRT).date(), [], []
    for path in sorted(VIDEOS_DIR.glob("*.md")):
        try:
            raw = path.read_text(encoding="utf-8")
            if "—" in raw or "–" in raw:
                raise ValueError(f"{path.name}: tem travessão; use vírgula, dois-pontos ou ponto final")
            meta, corpo = parse_front_matter(raw, path)
            faltando = [k for k in ("titulo", "resumo", "data", "duracao") if not meta.get(k)]
            faltando += [ext for ext in (".mp4", ".jpg") if not path.with_suffix(ext).exists()]
            if faltando:
                raise ValueError(f"{path.name}: falta {', '.join(faltando)}")
            if path.stem != slugify(path.stem) or not str(meta["duracao"]).isdigit():
                raise ValueError(f"{path.name}: nome do arquivo ou 'duracao' (em segundos) inválido")
            v = {**meta, "slug": path.stem, "url": f"/videos/{path.stem}/", "data": parse_date(meta["data"], path, "data"),
                 "duracao": int(meta["duracao"]), "html": render_markdown(corpo)}
            fontes = meta.get("fontes", [])
            v["fontes"] = fontes if isinstance(fontes, list) else [fontes]
            if incluir_rascunhos or v["data"] <= hoje:
                videos.append(v)
        except ValueError as erro:
            erros.append(str(erro))
    if erros:
        sys.exit("Erros nos vídeos:\n  - " + "\n  - ".join(erros))
    return sorted(videos, key=lambda v: (v["data"], v["slug"]), reverse=True)


def video_card(v: dict) -> str:
    return f"""<article class="video-card">
  <a href="{v['url']}">
    <span class="video-capa"><img src="{v['url']}capa.jpg" alt="" width="540" height="960" loading="lazy"><span class="video-play" aria-hidden="true"></span><span class="video-tempo">{v['duracao'] // 60}:{v['duracao'] % 60:02d}</span></span>
    <h3>{e(v['titulo'])}</h3>
    <span class="post-meta">{data_curta(v['data'])}</span>
  </a>
</article>"""


def pagina_videos(videos: list[dict]) -> str:
    cards = "\n".join(video_card(v) for v in videos)
    body = f"""<section class="hero hero--blog">
  <div class="wrap">
    <span class="eyebrow">Vídeos TM Controladoria</span>
    <h1>Contabilidade <em>em um minuto</em></h1>
    <p class="lead lead--light">Vídeos curtos sobre impostos, golpes, MEI e gestão, para quem tem empresa e pouco tempo.</p>
  </div>
</section>

<section class="section section--blog">
  <div class="wrap">
    <div class="video-grid">
{cards}
    </div>
  </div>
</section>"""
    return page(title="Vídeos de contabilidade para sua empresa | TM", path="/videos/", ativo="/videos/", body=body,
                description="Vídeos curtos da TM Controladoria, de Uberaba/MG, sobre impostos, golpes, MEI, Simples Nacional e gestão da empresa.")


def pagina_video(v: dict, outros: list[dict]) -> str:
    url = SITE_URL + v["url"]
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["titulo"], "description": v["resumo"],
          "thumbnailUrl": [url + "capa.jpg"], "uploadDate": f"{v['data'].isoformat()}T12:00:00-03:00",
          "duration": f"PT{v['duracao'] // 60}M{v['duracao'] % 60}S", "contentUrl": url + "video.mp4", "inLanguage": "pt-BR",
          "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL}}
    fontes = "".join(f"<li>{fonte_html(f)}</li>" for f in v["fontes"])
    fontes = f'<aside class="post-sources"><h2>Fontes</h2><ul>{fontes}</ul></aside>' if fontes else ""
    mais = ""
    if outros:
        mais = ('<section class="section section--tight soft"><div class="wrap"><h2 class="related-title">Mais vídeos</h2>'
                '<div class="video-grid">' + "\n".join(video_card(o) for o in outros[:4]) + "</div></div></section>")
    wa = link_wa(f"Olá! Vi o vídeo “{v['titulo']}” no site e gostaria de conversar.")
    body = f"""<section class="hero hero--post">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Você está em"><a href="/">Início</a> / <a href="/videos/">Vídeos</a></nav>
    <h1>{e(v['titulo'])}</h1>
    <p class="lead lead--light">{e(v['resumo'])}</p>
    <p class="post-byline"><time datetime="{v['data'].isoformat()}">{data_br(v['data'])}</time></p>
  </div>
</section>

<section class="section section--post">
  <div class="wrap video-pagina">
    <video class="video-player" controls playsinline preload="none" poster="{v['url']}capa.jpg" width="720" height="1280">
      <source src="{v['url']}video.mp4" type="video/mp4">
    </video>
    <div>
      <div class="prose">
{v['html']}
      </div>
      {fontes}
      <p><a class="btn btn--green" href="{wa}" target="_blank" rel="noopener">Falar no WhatsApp</a></p>
    </div>
  </div>
</section>

{mais}"""
    return page(title=encurtar(v["titulo"], MAX_TITULO - 5) + " | TM", description=encurtar(v["resumo"], MAX_DESCRICAO),
                path=v["url"], body=body, wa=wa, ativo="/videos/", og_type="video.other", og_title=v["titulo"],
                extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def pagina_privacidade() -> str:
    if WEB3FORMS_KEY:
        form = ("<li><strong>Formulário do site:</strong> nome, WhatsApp, empresa e a mensagem que você escreve. Servem para "
                "responder ao seu pedido. O envio passa pelo Web3Forms, serviço que entrega a mensagem no nosso e-mail.</li>")
    else:
        form = ""
    if GA4_ID:
        ga = ("<li><strong>Google Analytics:</strong> páginas visitadas, cliques em contato, tipo de aparelho e região "
              "aproximada, por meio de cookies. Serve para saber quais conteúdos ajudam mais. Só é ativado se você clicar em "
              "“Aceitar” no aviso de cookies.</li>")
        cookies = ("<h2>Cookies</h2><p>Os cookies de medição ficam bloqueados até o seu aceite. Se você recusar, o site funciona "
                   "do mesmo jeito. Para mudar de ideia, use “Preferências de cookies”, no rodapé de qualquer página. A sua "
                   "escolha fica guardada só no seu navegador.</p>")
    else:
        ga = ""
        cookies = "<h2>Cookies</h2><p>Hoje este site não usa cookies de medição nem de publicidade.</p>"
    body = f"""<section class="hero hero--post">
  <div class="wrap wrap--post">
    <h1>Política de privacidade</h1>
    <p class="lead lead--light">Quais dados este site coleta, para que servem e como pedir a exclusão.</p>
    <p class="post-byline">Atualizada em {data_br(PRIVACIDADE_EM)}</p>
  </div>
</section>

<section class="section section--post">
  <div class="wrap wrap--post">
    <div class="prose">
<h2>Quem é o responsável</h2>
<p>{RAZAO_SOCIAL}, CNPJ {CNPJ}, {RUA}, {COMPLEMENTO}, Uberaba/MG, CEP {CEP}. Contato para assuntos de privacidade: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Quais dados coletamos e para quê</h2>
<ul>
{form}
<li><strong>WhatsApp, telefone e e-mail:</strong> o seu contato e o que você nos escreve ou conta. Servem para atender você e, se for o caso, preparar uma proposta. O formulário do topo da página inicial só monta a mensagem e abre o seu WhatsApp: o site não guarda o que você digitou. A conversa pelo WhatsApp também segue as regras de privacidade do próprio aplicativo.</li>
{ga}
<li><strong>Mapa do Google:</strong> a página inicial mostra a localização do escritório pelo Google Maps. O mapa só é carregado quando você chega até ele na página e, nesse momento, o Google recebe o seu endereço IP e pode usar cookies próprios, conforme a política dele.</li>
<li><strong>Dados técnicos de acesso:</strong> o site fica hospedado no GitHub Pages. Esse serviço recebe o endereço IP de quem acessa, como acontece em qualquer página da internet, para entregar o conteúdo e manter a segurança.</li>
</ul>
<p>Não vendemos dados pessoais.</p>
{cookies}
<h2>Por quanto tempo guardamos</h2>
<p>Pelo tempo necessário para responder ao seu contato. Se você se tornar cliente, os documentos seguem os prazos de guarda exigidos pela legislação.</p>
<h2>Como pedir acesso, correção ou exclusão</h2>
<p>Escreva para <a href="mailto:{EMAIL}?subject=Privacidade">{EMAIL}</a> com o assunto “Privacidade” e diga o que deseja: saber quais dados temos, corrigir ou excluir. Podemos pedir uma confirmação de identidade antes de atender. Alguns dados podem ser mantidos quando a lei obrigar, e nesse caso explicamos o motivo.</p>
<p>Esses direitos estão na Lei Geral de Proteção de Dados (<a href="https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm" target="_blank" rel="noopener">Lei 13.709/2018</a>). Você também pode procurar a Autoridade Nacional de Proteção de Dados (ANPD).</p>
    </div>
  </div>
</section>"""
    return page(title="Política de privacidade | TM", description="Quais dados o site da TM Controladoria coleta, para que "
                "servem e como pedir acesso, correção ou exclusão.", path="/politica-de-privacidade/", body=body, ativo="")


def pagina_404() -> str:
    links = "\n".join(f'      <a href="/{s}/">{nome}</a>' for s, (nome, _) in SERVICOS.items())
    body = f"""<section class="hero hero--blog">
  <div class="wrap">
    <span class="eyebrow">Erro 404</span>
    <h1>Página <em>não encontrada</em></h1>
    <p class="lead lead--light">O endereço pode ter mudado ou ter sido digitado errado. Escolha um dos caminhos abaixo.</p>
    <div class="hero-actions">
      <a class="btn btn--gold" href="/">Ir para a página inicial</a>
      <a class="btn btn--ghost" href="{link_wa()}" target="_blank" rel="noopener">Falar no WhatsApp</a>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap center">
    <h2>Nossos serviços</h2>
    <div class="svc-outros">
{links}
      <a href="/blog/">Artigos do blog</a>
    </div>
  </div>
</section>"""
    return page(title="Página não encontrada | TM", description="Página não encontrada no site da TM Controladoria.",
                path="/404.html", body=body, ativo="", indexar=False)


# Redirecionamentos em vigor neste build: endereço antigo -> novo (slugs do blog).
redirecionados: dict[str, str] = {}


def aplicar_redirecionamentos(posts: list[Post]) -> list[Post]:
    """Preenche `redirecionados` e devolve só os posts que continuam com página própria."""
    redirecionados.clear()
    redirecionados.update(REDIRECIONAMENTOS)
    hoje = datetime.now(BRT).date()
    redirecionados.update({slug: CALENDARIO for slug, ate in PRAZOS_ATE.items() if hoje > ate})
    return [p for p in posts if p.slug not in redirecionados]


def trocar_links_antigos(conteudo: str) -> str:
    """Links internos para um endereço antigo passam a apontar para o novo."""
    return re.sub(r'href="/blog/([a-z0-9-]+)/?(#[^"]*)?"',
                  lambda m: f'href="/blog/{redirecionados[m.group(1)]}/"' if m.group(1) in redirecionados else m.group(0),
                  conteudo)


def pagina_redirecionada(novo: str) -> str:
    url = f"{SITE_URL}/blog/{novo}/"
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Página movida</title>
  <link rel="canonical" href="{url}">
  <meta http-equiv="refresh" content="0; url={url}">
</head>
<body>
  <a href="{url}">Esta página mudou de endereço</a>
</body>
</html>
"""


def tirar_links_sem_destino(posts: list[Post]) -> None:
    """Link para artigo que não está no ar (rascunho, data futura ou inexistente) vira texto comum.
    Quando o artigo for publicado, o link volta sozinho no build seguinte."""
    no_ar = {p.slug for p in posts} | {"categoria"}
    for p in posts:
        def troca(m: re.Match) -> str:
            if m.group(1) == p.slug:
                return m.group(2)
            if m.group(1) in no_ar:
                return m.group(0)
            print(f"Aviso: {p.slug} cita /blog/{m.group(1)}/, que não está no ar; o link saiu e o texto ficou.")
            return m.group(2)
        p.html = re.sub(r'<a href="/blog/([a-z0-9-]+)/?(?:#[^"]*)?"[^>]*>(.*?)</a>', troca,
                        trocar_links_antigos(p.html), flags=re.S)


def home_section(posts: list[Post]) -> str:
    if not posts:
        return ""
    cards = "\n".join(post_card(p) for p in posts[:3])
    return f"""<section class="section soft" id="blog">
  <div class="wrap">
    <div class="center">
      <span class="eyebrow eyebrow--dark">Blog</span>
      <h2>Contabilidade explicada para quem decide</h2>
      <p class="lead">Reforma Tributária, Simples Nacional, prazos e Imposto de Renda: o que mudou e o que fazer, em linguagem de dono de empresa.</p>
    </div>
    <div class="post-grid" style="margin-top:44px">
{cards}
    </div>
    <div class="cta-actions" style="margin-top:34px;justify-content:center">
      <a class="btn btn--outline" href="/blog/">Ver todos os artigos</a>
    </div>
  </div>
</section>"""


# --------------------------------------------------------------------------- #
# Arquivos auxiliares
# --------------------------------------------------------------------------- #
def _tamanho(p: Post, arquivo: str) -> int:
    alvo = OUT / p.url.strip("/") / arquivo
    return alvo.stat().st_size if alvo.exists() else 0


def _estilo_capa(p: Post, posts: list[Post]) -> int:
    """Estilo da capa: posts do mesmo dia nunca repetem, e o rodízio avança a cada dia."""
    do_dia = sorted(r.slug for r in posts if r.data == p.data)
    return (p.data.toordinal() * len(do_dia) + do_dia.index(p.slug)) % len(capas.ESTILOS)


def _modelo_instagram(p: Post, posts: list[Post]) -> int:
    """Modelo da imagem do Instagram. Os posts do dia se alternam entre os 5 modelos, sem
    repetir (se forem até 5), e a ordem muda a cada dia. Post com 'grafico' fica com um
    dos modelos de dados (2 claro, 4 escuro); os outros posts ocupam os modelos que sobram."""
    n = len(capas.MODELOS_INSTAGRAM)
    do_dia = sorted((r for r in posts if r.data == p.data), key=lambda r: r.slug)
    rodizio = [(p.data.toordinal() + i) % n for i in range(n)]
    usados: dict[str, int] = {}
    for r in [r for r in do_dia if r.grafico] + [r for r in do_dia if not r.grafico]:
        livres = [m for m in rodizio if m not in usados.values()] or rodizio
        if r.grafico:
            livres = [m for m in livres if m in (2, 4)] or [2, 4]
        usados[r.slug] = livres[0]
    return usados[p.slug]


# Dias em que o artigo vai para o feed das redes (0 = segunda): segunda, quarta e sexta.
# Na terça e na quinta saem os Stories do Instagram e do Facebook. Vale a partir da data abaixo.
DIAS_FEED_REDES = (0, 2, 4)
DIAS_FEED_A_PARTIR = date(2026, 12, 28)
# Desde 04/01/2027 só há artigo novo nos dias de feed. O de segunda e o de quarta voltam no dia
# seguinte como Stories, e as redes continuam com a mesma agenda.
DIAS_COM_STORY_NO_DIA_SEGUINTE = (0, 2)
STORY_NO_DIA_SEGUINTE_A_PARTIR = date(2027, 1, 4)


def _no_feed_das_redes(p: Post, posts: list[Post]) -> bool:
    """Nos dias de feed, um post vai para o feed das redes (se houver mais de um no dia, o
    'Guia definitivo', ou o primeiro em ordem alfabética); os outros vão para os Stories."""
    if p.data >= DIAS_FEED_A_PARTIR and p.data.weekday() not in DIAS_FEED_REDES:
        return False
    do_dia = sorted((r for r in posts if r.data == p.data and r.tem_capa), key=lambda r: r.slug)
    guias = [r for r in do_dia if r.slug.startswith("guia-definitivo") or
             r.titulo.lower().startswith("guia definitivo")]
    escolhido = (guias or do_dia)[0]
    return escolhido is p


def _dia_do_story(p: Post, posts: list[Post]) -> date | None:
    """Dia em que o artigo do feed volta como Story, se esse dia não tiver artigo próprio."""
    seguinte = p.data + timedelta(days=1)
    if (p.data < STORY_NO_DIA_SEGUINTE_A_PARTIR or p.data.weekday() not in DIAS_COM_STORY_NO_DIA_SEGUINTE
            or not _no_feed_das_redes(p, posts) or any(r.data == seguinte and r.tem_capa for r in posts)):
        return None
    return seguinte


def _story_com_layout_fixo(p: Post, posts: list[Post]) -> bool:
    """O layout fixo do feed é o 6º modelo dos Stories e reveza com os 5 do instagram.jpg:
    em dia de um Story só, aparece 1 vez a cada 6; com vários no dia, um deles o usa."""
    dia = _dia_do_story(p, posts)
    if dia:
        return dia.toordinal() % (len(capas.MODELOS_INSTAGRAM) + 1) == 0
    stories = sorted((r for r in posts if r.data == p.data and r.tem_capa
                      and not _no_feed_das_redes(r, posts)), key=lambda r: r.slug)
    if len(stories) == 1:
        return stories[0] is p and p.data.toordinal() % (len(capas.MODELOS_INSTAGRAM) + 1) == 0
    return bool(stories) and stories[p.data.toordinal() % len(stories)] is p


def _imagem_feed(p: Post) -> str:
    if not p.tem_capa:
        return ""
    url = f"{SITE_URL}{p.url}instagram.jpg"
    tamanho = _tamanho(p, "instagram.jpg")
    return (f'    <enclosure url="{url}" length="{tamanho}" type="image/jpeg"/>\n'
            f'    <media:content url="{url}" medium="image" type="image/jpeg" width="1080" height="1350"/>\n')


def feed(posts: list[Post]) -> str:
    def rfc822(d: date) -> str:
        return datetime(d.year, d.month, d.day, 6, 0, tzinfo=BRT).strftime("%a, %d %b %Y %H:%M:%S -0300")
    items = "\n".join(f"""  <item>
    <title>{e(p.titulo)}</title>
    <link>{SITE_URL}{p.url}</link>
    <guid>{SITE_URL}{p.url}</guid>
    <pubDate>{rfc822(p.data)}</pubDate>
    <category>{e(p.categoria)}</category>
    <description>{e(p.resumo)}</description>
{_imagem_feed(p)}  </item>""" for p in posts[:30])
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>Blog {SITE_NAME}</title>
  <link>{SITE_URL}/blog/</link>
  <description>Reforma Tributária, Simples Nacional, prazos e Imposto de Renda.</description>
  <language>pt-BR</language>
{items}
</channel>
</rss>
"""


HASHTAGS = {
    "Reforma Tributária": "#reformatributaria #ibs #cbs",
    "Simples Nacional": "#simplesnacional #das #pequenasempresas",
    "MEI": "#mei #microempreendedor",
    "Prazos e Agenda": "#agendafiscal #prazos",
    "Pessoa Física": "#impostoderenda #irpf",
    "Trabalhista e Folha": "#departamentopessoal #folhadepagamento",
    "Gestão e Controladoria": "#gestaofinanceira #controladoria",
}


# A partir desta data, o Instagram não repete "Guia definitivo" na arte nem na legenda.
SEM_GUIA_A_PARTIR = date(2026, 12, 24)


def titulo_instagram(p: Post) -> str:
    """Título para a arte e a legenda do Instagram, sem o "Guia definitivo" do começo, que
    deixava o perfil repetitivo. O título do blog e o <title> dos feeds não mudam: o Make
    usa o "Guia definitivo" do <title> para escolher o post do LinkedIn."""
    if p.data < SEM_GUIA_A_PARTIR:
        return p.titulo
    t = re.sub(r"^guia definitivo\s*(?::|(?:sobre\s+(?:o|a|os|as)|d[oae]s?|sobre)\s)\s*", "", p.titulo, flags=re.I)
    if t == p.titulo:  # "Guia definitivo para abrir empresa" vira "Guia para abrir empresa"
        t = re.sub(r"^guia definitivo\s+", "Guia ", p.titulo, flags=re.I)
    # Maiúscula no começo, menos em siglas como e-CAC e eSocial.
    return t if re.match(r"[a-z]-?[A-Z]", t) else t[:1].upper() + t[1:]


def legenda_instagram(p: Post) -> str:
    return (f"{titulo_instagram(p)}\n\n{p.resumo}\n\n"
            f"Artigo completo no link da bio (tmcontroladoria.com.br/blog).\n\n"
            f"{HASHTAGS.get(p.categoria, '')} #contabilidade #empresas #uberaba #tmcontroladoria")


def legenda_facebook(p: Post) -> str:
    # No Facebook o link na legenda é clicável: vai o endereço do artigo, e menos hashtags.
    return (f"{p.titulo}\n\n{p.resumo}\n\n"
            f"Leia o artigo completo: {SITE_URL}{p.url}\n\n"
            f"{HASHTAGS.get(p.categoria, '')} #contabilidade #uberaba")


def feed_social(posts: list[Post], rede: str = "instagram") -> str:
    """Feed para a automação das redes (Make, Buffer etc.): um item por post com capa,
    legenda pronta em <description> e a imagem 1080x1350 em <enclosure>.
    rede: "instagram" (link na bio) ou "facebook" (link clicável na legenda).
    Só entram posts de segunda a sexta: os de sábado e domingo saem apenas no blog.
    O artigo de segunda e o de quarta ganham um segundo item, o Story do dia seguinte."""
    legenda = legenda_facebook if rede == "facebook" else legenda_instagram
    nome = "Facebook" if rede == "facebook" else "Instagram"
    def horario(p: Post) -> datetime:
        # Horário diferente para cada post do mesmo dia (12:00, 12:01...): a automação usa a data
        # para saber o que já publicou e pularia posts com horário repetido.
        do_dia = sorted(r.slug for r in posts if r.data == p.data)
        d = p.data
        return datetime(d.year, d.month, d.day, 12, 0, tzinfo=BRT) + timedelta(minutes=do_dia.index(p.slug))
    hoje = datetime.now(BRT).date()
    saidas = []  # (horário, artigo, identificação, vai para o feed?)
    for p in [p for p in posts if p.tem_capa][:20]:
        if p.data.weekday() >= 5:  # sábado ou domingo
            continue
        no_feed = _no_feed_das_redes(p, posts)
        if rede == "facebook":
            no_feed = no_feed or p.data < DIAS_FEED_A_PARTIR
        saidas.append((horario(p), p, f"{rede}-{p.slug}", no_feed))
        # O Story só entra no feed quando o dia dele chega: o Make publica tudo o que encontra.
        if _dia_do_story(p, posts) and p.data != hoje:
            saidas.append((horario(p) + timedelta(days=1), p, f"{rede}-story-{p.slug}", False))
    itens = []
    for quando, p, identificacao, no_feed in sorted(saidas, key=lambda s: s[0], reverse=True):
        # O Make decide pelo nome do arquivo: story.jpg (1080x1920) vai para os Stories; feed.jpg
        # (Instagram) e instagram.jpg (Facebook e LinkedIn) vão para o feed.
        arquivo, alt = ("story.jpg", 1920) if not no_feed else (
            "instagram.jpg" if rede == "facebook" else "feed.jpg", 1350)
        img = f"{SITE_URL}{p.url}{arquivo}"
        itens.append(f"""  <item>
    <title>{e(p.titulo)}</title>
    <link>{SITE_URL}{p.url}</link>
    <guid isPermaLink="false">{identificacao}</guid>
    <pubDate>{quando.strftime("%a, %d %b %Y %H:%M:%S -0300")}</pubDate>
    <category>{e(p.categoria)}</category>
    <description>{e(legenda(p))}</description>
    <enclosure url="{img}" length="{_tamanho(p, arquivo)}" type="image/jpeg"/>
    <media:content url="{img}" medium="image" type="image/jpeg" width="1080" height="{alt}"/>
  </item>""")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>TM Controladoria: posts para o {nome}</title>
  <link>{SITE_URL}/blog/</link>
  <description>Capas e legendas prontas dos posts do blog, para publicação automática no {nome}.</description>
  <language>pt-BR</language>
{chr(10).join(itens)}
</channel>
</rss>
"""


def sitemap(posts: list[Post], paths: list[str]) -> str:
    urls = [f"  <url><loc>{SITE_URL}{p}</loc></url>" for p in paths]
    urls += [f"  <url><loc>{SITE_URL}{p.url}</loc><lastmod>{(p.atualizado or p.data).isoformat()}</lastmod></url>"
             for p in posts]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")


# Subpasta de publicação (ex.: "/tmcontroladoria-site" no endereço provisório do GitHub Pages).
# Vazio quando o site está na raiz do domínio próprio.
BASE_PATH = os.environ.get("BASE_PATH", "").rstrip("/")


def with_base(content: str) -> str:
    if not BASE_PATH:
        return content
    return re.sub(r'(href|src)="/(?!/)', rf'\1="{BASE_PATH}/', content)


def write(path: str, content: str) -> None:
    target = OUT / path.lstrip("/")
    if path.endswith("/"):
        target = target / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.suffix == ".html":
        content = with_base(trocar_links_antigos(content))
    target.write_text(content, encoding="utf-8")


# --------------------------------------------------------------------------- #
def build(incluir_rascunhos: bool = False) -> list[Post]:
    posts = aplicar_redirecionamentos(load_posts(incluir_rascunhos))
    paginas = load_posts(incluir_rascunhos, PAGINAS_DIR)
    tirar_links_sem_destino(posts + paginas)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    for name in STATIC_FILES:
        src = ROOT / name
        if name == "index.html":
            write("/", montar_estatica(src.read_text(encoding="utf-8").replace("<!-- BLOG:ULTIMOS -->", home_section(posts))))
        elif name.endswith(".html"):
            write("/" + name, montar_estatica(src.read_text(encoding="utf-8"), "/" + name))
        else:
            shutil.copy2(src, OUT / name)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copy2(ROOT / "assets" / "favicon.ico", OUT / "favicon.ico")
    # Arquivos de verificação (Google Search Console, Bing etc.) copiados sem alteração
    for src in list(ROOT.glob("google*.html")) + list(ROOT.glob("BingSiteAuth.xml")):
        shutil.copy2(src, OUT / src.name)

    # Páginas de serviço
    paginas_servico = [s for s in PAGINAS_SERVICO + PAGINAS_EMPRESA if (ROOT / s / "index.html").exists()]
    for slug in paginas_servico:
        write(f"/{slug}/", montar_estatica((ROOT / slug / "index.html").read_text(encoding="utf-8"), f"/{slug}/"))

    contagem = {c: sum(1 for p in posts if p.categoria == c) for c in CATEGORIES}
    listados = ["/", "/parceiros.html", "/blog/"] + [f"/{s}/" for s in paginas_servico]
    videos = load_videos(incluir_rascunhos)
    if videos:
        listados.append("/videos/")
        write("/videos/", pagina_videos(videos))
    for v in videos:
        listados.append(v["url"])
        write(v["url"], pagina_video(v, [o for o in videos if o is not v]))
        shutil.copy2(VIDEOS_DIR / f"{v['slug']}.mp4", OUT / v["url"].strip("/") / "video.mp4")
        shutil.copy2(VIDEOS_DIR / f"{v['slug']}.jpg", OUT / v["url"].strip("/") / "capa.jpg")
    listados.append("/politica-de-privacidade/")
    write("/politica-de-privacidade/", pagina_privacidade())
    write("/404.html", pagina_404())

    for path, content in listing_pages(
            posts, "/blog/", "Contabilidade <em>sem complicação</em>",
            "Reforma Tributária, Simples Nacional, prazos e Imposto de Renda: o que mudou e o que fazer.",
            None, contagem).items():
        write(path, content)

    for cat, s in CATEGORIES.items():
        doc = [p for p in posts if p.categoria == cat]
        if not doc:
            continue
        base = f"/blog/categoria/{s}/"
        listados.append(base)
        for path, content in listing_pages(doc, base, e(cat), f"Todos os artigos sobre {cat.lower()}.",
                                           cat, contagem).items():
            write(path, content)

    for p in posts:
        mesma = [r for r in posts if r is not p and r.categoria == p.categoria]
        outras = [r for r in posts if r is not p and r.categoria != p.categoria]
        write(p.url, post_page(p, (mesma + outras)[:3]))
        # Capas: capa.jpg (prévia de link, 1200x630) e instagram.jpg (feed do Instagram, 1080x1350)
        if p.tem_capa:
            capas.gerar_capas(p.titulo, p.categoria, p.resumo, OUT / p.url.strip("/"),
                              estilo=_estilo_capa(p, posts), modelo=_modelo_instagram(p, posts),
                              grafico=p.grafico, centro=p.grafico_centro)
            capas.gerar_instagram(titulo_instagram(p), p.categoria, p.resumo, OUT / p.url.strip("/"),
                                  grafico=p.grafico, centro=p.grafico_centro,
                                  story_fixo=_story_com_layout_fixo(p, posts))

    for p in paginas:
        write(p.url, post_page(p, [r for r in posts if r.categoria == p.categoria][:3]))
    for antigo, novo in redirecionados.items():
        write(f"/blog/{antigo}/", pagina_redirecionada(novo))

    write("/feed.xml", feed(posts))
    write("/instagram.xml", feed_social(posts, "instagram"))
    write("/facebook.xml", feed_social(posts, "facebook"))
    write("/sitemap.xml", sitemap(paginas + posts, listados))
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    print(f"OK: {len(posts)} posts publicados em {OUT.relative_to(ROOT)}/")
    return posts


if __name__ == "__main__":
    build(incluir_rascunhos="--rascunhos" in sys.argv)
    if "--serve" in sys.argv:
        import functools
        import http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Servindo em http://localhost:8000 (Ctrl+C para parar)")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
