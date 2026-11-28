"""Gera as imagens de capa de cada post (usadas pelo build.py).

- capa.jpg       1200x630  : prévia do link (WhatsApp, LinkedIn, Facebook, Google).
- instagram.jpg  1080x1350 : post do feed do Instagram (formato 4:5).

Mesma identidade da imagem de compartilhamento do site (assets/og-image.png):
fundo verde, faixa dourada à esquerda, título em Playfair Display e textos em DM Sans.
As fontes ficam em fonts/ (licença OFL).
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent / "fonts"

VERDE_ESCURO = (29, 92, 58)     # --green-950
VERDE = (44, 129, 83)           # --green-800
DOURADO = (220, 190, 120)       # --gold-600
DOURADO_CLARO = (246, 226, 180)  # --gold-400
BRANCO = (255, 255, 255)
VERDE_TEXTO = (198, 242, 213)   # --mint-200


@lru_cache(maxsize=None)
def _fonte(nome: str, peso: str, tamanho: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / f"{nome}.ttf"), tamanho)
    f.set_variation_by_name(peso)
    return f


def _serif(tamanho: int, peso: str = "Bold") -> ImageFont.FreeTypeFont:
    return _fonte("PlayfairDisplay", peso, tamanho)


def _sans(tamanho: int, peso: str = "Medium") -> ImageFont.FreeTypeFont:
    return _fonte("DMSans", peso, tamanho)


@lru_cache(maxsize=None)
def _fundo(largura: int, altura: int) -> Image.Image:
    """Degradê diagonal (mais claro no canto superior direito), com a faixa dourada à esquerda."""
    base = Image.linear_gradient("L")  # vertical: preto em cima, branco embaixo
    horizontal = base.rotate(90).transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((largura, altura))
    vertical = ImageChops.invert(base).resize((largura, altura))
    grad = ImageChops.add(horizontal, vertical, scale=2.0).point(lambda v: round(v * 0.75))
    img = Image.composite(Image.new("RGB", (largura, altura), VERDE),
                          Image.new("RGB", (largura, altura), VERDE_ESCURO), grad)
    ImageDraw.Draw(img).rectangle([0, 0, round(largura * 0.009), altura], fill=DOURADO)
    return img


def _quebrar(texto: str, fonte: ImageFont.FreeTypeFont, largura: int) -> list[str]:
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = f"{atual} {palavra}".strip()
        if fonte.getlength(teste) <= largura or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def _titulo_ajustado(texto: str, largura: int, altura: int, maior: int, menor: int):
    """Maior tamanho de fonte em que o título cabe na caixa (largura x altura)."""
    for tam in range(maior, menor - 1, -2):
        fonte = _serif(tam)
        linhas = _quebrar(texto, fonte, largura)
        entrelinha = round(tam * 1.2)
        # Evita linha com uma palavrinha sozinha ("e", "a", "de"): tenta um tamanho menor.
        palavra_solta = len(linhas) > 1 and any(len(l) <= 3 for l in linhas)
        if (len(linhas) * entrelinha <= altura and not palavra_solta
                and all(fonte.getlength(l) <= largura for l in linhas)):
            return fonte, linhas, entrelinha
    fonte = _serif(menor)
    entrelinha = round(menor * 1.2)
    linhas = _quebrar(texto, fonte, largura)[: max(1, altura // entrelinha)]
    return fonte, linhas, entrelinha


def _logo(draw: ImageDraw.ImageDraw, x: int, y: int, escala: float) -> None:
    """'TM.' com o ponto dourado e o nome ao lado, como no cabeçalho do site."""
    tm = _serif(round(110 * escala))
    draw.text((x, y), "TM", font=tm, fill=BRANCO, anchor="ls")
    fim = x + tm.getlength("TM")
    r = round(9 * escala)
    draw.ellipse([fim + r * 0.6, y - 2 * r, fim + r * 2.6, y], fill=DOURADO_CLARO)
    barra_x = round(fim + 52 * escala)
    draw.line([barra_x, y - round(96 * escala), barra_x, y + round(10 * escala)],
              fill=(255, 255, 255, 160), width=max(2, round(2 * escala)))
    nome = _sans(round(24 * escala), "SemiBold")
    tx = barra_x + round(28 * escala)
    draw.text((tx, y - round(52 * escala)), "CONTROLADORIA E", font=nome, fill=VERDE_TEXTO, anchor="ls")
    draw.text((tx, y - round(14 * escala)), "SOLUÇÕES CONTÁBEIS", font=nome, fill=VERDE_TEXTO, anchor="ls")


def _arte(largura: int, altura: int, titulo: str, categoria: str, *, margem: int,
          escala: float, titulo_max: int, titulo_min: int, rodape_esq: str, rodape_dir: str,
          resumo: str = "") -> Image.Image:
    img = _fundo(largura, altura).copy()
    d = ImageDraw.Draw(img)

    topo = margem + round(100 * escala)
    _logo(d, margem, topo, escala)

    cat_y = topo + round(110 * escala)
    d.text((margem, cat_y), categoria.upper(), font=_sans(round(26 * escala), "Bold"),
           fill=DOURADO, anchor="lt")

    rodape_y = altura - margem
    linha_y = rodape_y - round(70 * escala)
    caixa_topo = cat_y + round(70 * escala)
    caixa_alt = linha_y - round(40 * escala) - caixa_topo
    fonte, linhas, entrelinha = _titulo_ajustado(titulo, largura - 2 * margem, caixa_alt,
                                                 titulo_max, titulo_min)
    # Título alinhado ao topo da caixa, com linhas posicionadas pela linha de base
    # (espaçamento uniforme, com ou sem acentos e descendentes).
    y = caixa_topo + round(fonte.size * 0.95)
    for linha in linhas:
        d.text((margem, y), linha, font=fonte, fill=BRANCO, anchor="ls")
        y += entrelinha

    # Resumo abaixo do título, só se couber inteiro (títulos curtos deixam espaço livre).
    if resumo:
        fr = _sans(round(36 * escala), "Regular")
        er = round(fr.size * 1.4)
        linhas_r = _quebrar(resumo, fr, largura - 2 * margem)
        y_r = y - entrelinha + round(fonte.size * 0.35) + round(60 * escala)
        if y_r + len(linhas_r) * er <= linha_y - round(40 * escala):
            for linha in linhas_r:
                d.text((margem, y_r), linha, font=fr, fill=VERDE_TEXTO, anchor="ls")
                y_r += er

    d.line([margem, linha_y, largura - margem, linha_y], fill=(116, 170, 140), width=2)
    rod = _sans(round(26 * escala), "SemiBold")
    d.text((margem, rodape_y), rodape_esq, font=rod, fill=BRANCO, anchor="ls")
    d.text((largura - margem, rodape_y), rodape_dir, font=_sans(round(26 * escala), "Regular"),
           fill=VERDE_TEXTO, anchor="rs")
    return img


def gerar_capas(titulo: str, categoria: str, resumo: str, pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    _arte(1200, 630, titulo, categoria, margem=90, escala=0.62, titulo_max=72, titulo_min=36,
          rodape_esq="tmcontroladoria.com.br/blog", rodape_dir="Uberaba/MG").save(
        pasta / "capa.jpg", quality=88, optimize=True, progressive=True)
    _arte(1080, 1350, titulo, categoria, margem=90, escala=1.0, titulo_max=112, titulo_min=52,
          rodape_esq="Leia no blog: link na bio", rodape_dir="Uberaba/MG", resumo=resumo).save(
        pasta / "instagram.jpg", quality=90, optimize=True)
