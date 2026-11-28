"""Gera as imagens de capa de cada post (usadas pelo build.py).

- capa.jpg       1200x630  : prévia do link (WhatsApp, LinkedIn, Facebook, Google).
- instagram.jpg  1080x1350 : post do feed do Instagram (formato 4:5).

Visual: um bloco com degradê suave em verdes, menta e dourado (manchas desfocadas que
mudam de posição a cada post), o ícone da categoria num quadro de vidro e um painel
branco com o título. Cada post tem sempre a mesma arte, gerada a partir do endereço.

Opcional: se houver fotos em fotos-capa/ (JPG ou PNG, horizontais), elas entram no lugar
do degradê, variando entre os posts.

Fontes em fonts/ (licença OFL).
"""
from __future__ import annotations

import hashlib
import random
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent
FONTS = RAIZ / "fonts"
FOTOS = RAIZ / "fotos-capa"

VERDE = (29, 92, 58)            # --green-950
MENTA_FORTE = (198, 242, 213)   # --mint-200
DOURADO = (220, 190, 120)       # --gold-600
TINTA = (31, 41, 51)            # --ink
CINZA = (91, 107, 123)          # --slate
LINHA = (226, 232, 228)
BRANCO = (255, 255, 255)

# Cores das manchas do degradê (paleta do site)
MANCHAS = [(76, 199, 129), (55, 155, 101), (246, 226, 180), (198, 242, 213), (37, 110, 71),
           (120, 210, 160)]

SIMBOLOS = {
    "Reforma Tributária": "%",
    "Simples Nacional": "R$",
    "MEI": "MEI",
    "Prazos e Agenda": "calendario",
    "Pessoa Física": "IR",
    "Trabalhista e Folha": "CLT",
    "Gestão e Controladoria": "grafico",
}


@lru_cache(maxsize=None)
def _fonte(nome: str, peso: str, tamanho: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / f"{nome}.ttf"), tamanho)
    f.set_variation_by_name(peso)
    return f


def _serif(tamanho: int, peso: str = "Bold") -> ImageFont.FreeTypeFont:
    return _fonte("PlayfairDisplay", peso, tamanho)


def _sans(tamanho: int, peso: str = "Medium") -> ImageFont.FreeTypeFont:
    return _fonte("DMSans", peso, tamanho)


# --------------------------------------------------------------------------- #
# Arte do bloco: foto (opcional) ou degradê com ícone
# --------------------------------------------------------------------------- #
@lru_cache(maxsize=None)
def _lista_fotos() -> tuple[Path, ...]:
    if not FOTOS.is_dir():
        return ()
    return tuple(sorted(p for p in FOTOS.iterdir()
                        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}))


@lru_cache(maxsize=64)
def _abrir_foto(caminho: Path) -> Image.Image:
    return ImageOps.exif_transpose(Image.open(caminho)).convert("RGB")


def _foto(chave: str, tamanho: tuple[int, int]) -> Image.Image | None:
    fotos = _lista_fotos()
    if not fotos:
        return None
    indice = int(hashlib.md5(chave.encode("utf-8")).hexdigest(), 16) % len(fotos)
    return ImageOps.fit(_abrir_foto(fotos[indice]), tamanho, Image.Resampling.LANCZOS,
                        centering=(0.5, 0.45))


def _degrade(chave: str, tamanho: tuple[int, int]) -> Image.Image:
    """Manchas de cor grandes e desfocadas sobre menta: cada post tem uma combinação própria."""
    w, h = tamanho
    rnd = random.Random(chave)
    pw, ph = max(1, w // 6), max(1, h // 6)
    base = Image.new("RGB", (pw, ph), (232, 245, 237))
    d = ImageDraw.Draw(base)
    for cor in rnd.sample(MANCHAS, 4):
        r = rnd.uniform(0.35, 0.6) * max(pw, ph)
        cx, cy = rnd.uniform(-0.1, 1.1) * pw, rnd.uniform(-0.1, 1.1) * ph
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor)
    base = base.filter(ImageFilter.GaussianBlur(max(pw, ph) / 4.5))
    return base.resize((w, h), Image.Resampling.BICUBIC)


def _icone(d: ImageDraw.ImageDraw, cx: int, cy: int, lado: int, simbolo: str) -> None:
    """Símbolo da categoria em verde, centrado em (cx, cy), dentro de um quadrado de 'lado'."""
    t = max(4, round(lado * 0.07))  # espessura do traço
    if simbolo == "calendario":
        x0, y0, x1, y1 = cx - lado * 0.42, cy - lado * 0.36, cx + lado * 0.42, cy + lado * 0.42
        d.rounded_rectangle([x0, y0, x1, y1], radius=lado * 0.09, outline=VERDE, width=t)
        d.line([x0, y0 + lado * 0.2, x1, y0 + lado * 0.2], fill=VERDE, width=t)
        for fx in (0.3, 0.7):
            x = x0 + (x1 - x0) * fx
            d.line([x, y0 - lado * 0.1, x, y0 + lado * 0.07], fill=VERDE, width=t)
        r = lado * 0.045
        for i in range(3):
            for j in range(2):
                px = x0 + (x1 - x0) * (0.25 + 0.25 * i)
                py = y0 + lado * 0.38 + j * lado * 0.2
                d.ellipse([px - r, py - r, px + r, py + r],
                          fill=DOURADO if (i, j) == (2, 1) else VERDE)
    elif simbolo == "grafico":
        base_y = cy + lado * 0.38
        larg = lado * 0.17
        for i, alt in enumerate((0.35, 0.55, 0.8)):
            x = cx - lado * 0.36 + i * lado * 0.27
            d.rounded_rectangle([x, base_y - lado * alt, x + larg, base_y], radius=larg * 0.3,
                                fill=DOURADO if i == 2 else VERDE)
        d.line([cx - lado * 0.45, base_y + t, cx + lado * 0.45, base_y + t], fill=VERDE, width=t)
    else:
        tam = round(lado * {1: 0.8, 2: 0.56}.get(len(simbolo), 0.42))
        d.text((cx, cy), simbolo, font=_sans(tam, "Bold"), fill=VERDE, anchor="mm")


def _bloco_arte(img: Image.Image, chave: str, caixa: tuple[int, int, int, int],
                categoria: str, raio: int) -> None:
    x0, y0, x1, y1 = caixa
    w, h = x1 - x0, y1 - y0
    arte = _foto(chave, (w, h))
    if arte is None:
        arte = _degrade(chave, (w, h)).convert("RGBA")
        vidro = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        lado = round(min(w, h) * 0.42)
        cx, cy = w // 2, h // 2
        ImageDraw.Draw(vidro).rounded_rectangle(
            [cx - lado // 2, cy - lado // 2, cx + lado // 2, cy + lado // 2], radius=lado // 5,
            fill=(255, 255, 255, 170), outline=(255, 255, 255, 230), width=max(2, lado // 90))
        arte = Image.alpha_composite(arte, vidro)
        _icone(ImageDraw.Draw(arte), cx, cy, round(lado * 0.62), SIMBOLOS.get(categoria, "%"))
        arte = arte.convert("RGB")
    mascara = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, w - 1, h - 1], radius=raio, fill=255)
    img.paste(arte, (x0, y0), mascara)


# --------------------------------------------------------------------------- #
# Texto
# --------------------------------------------------------------------------- #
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
        entrelinha = round(tam * 1.18)
        # Evita linha com uma palavrinha sozinha ("e", "a", "de"): tenta um tamanho menor.
        palavra_solta = len(linhas) > 1 and any(len(l) <= 3 for l in linhas)
        if (len(linhas) * entrelinha <= altura and not palavra_solta
                and all(fonte.getlength(l) <= largura for l in linhas)):
            return fonte, linhas, entrelinha
    fonte = _serif(menor)
    entrelinha = round(menor * 1.18)
    linhas = _quebrar(texto, fonte, largura)[: max(1, altura // entrelinha)]
    return fonte, linhas, entrelinha


def _etiqueta(d: ImageDraw.ImageDraw, x: int, y: int, texto: str, tam: int) -> int:
    """Categoria: texto verde sobre fundo menta, cantos arredondados. Devolve a altura."""
    f = _sans(tam, "Bold")
    px, py = round(tam * 0.8), round(tam * 0.5)
    w = f.getlength(texto) + 2 * px
    h = tam + 2 * py
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=MENTA_FORTE)
    d.text((x + px, y + h / 2), texto, font=f, fill=VERDE, anchor="lm")
    return h


def _assinatura(d: ImageDraw.ImageDraw, x: int, y: int, tam: int, direita: str, largura: int) -> None:
    """'TM.' em verde com o ponto dourado e 'CONTROLADORIA' à esquerda; texto à direita."""
    tm = _serif(tam)
    d.text((x, y), "TM", font=tm, fill=VERDE, anchor="ls")
    fim = x + tm.getlength("TM")
    r = max(3, round(tam * 0.09))
    d.ellipse([fim + r * 0.5, y - 2 * r, fim + r * 2.5, y], fill=DOURADO)
    d.text((fim + r * 2.5 + round(tam * 0.4), y - round(tam * 0.05)), "CONTROLADORIA",
           font=_sans(round(tam * 0.34), "SemiBold"), fill=CINZA, anchor="ls")
    d.text((x + largura, y - round(tam * 0.05)), direita, font=_sans(round(tam * 0.4), "Medium"),
           fill=CINZA, anchor="rs")


# --------------------------------------------------------------------------- #
# Formatos
# --------------------------------------------------------------------------- #
def _instagram(titulo: str, categoria: str, resumo: str, chave: str) -> Image.Image:
    L, A, M = 1080, 1350, 84
    alt_arte = 610
    img = Image.new("RGB", (L, A), BRANCO)
    _bloco_arte(img, chave, (48, 48, L - 48, alt_arte), categoria, raio=40)
    d = ImageDraw.Draw(img)

    y = alt_arte + 58
    y += _etiqueta(d, M, y, categoria.upper(), 24) + 38
    rodape = A - 74
    caixa_alt = rodape - 76 - y
    fonte, linhas, entrelinha = _titulo_ajustado(titulo, L - 2 * M, caixa_alt, 78, 42)
    base = y + round(fonte.size * 0.92)
    for linha in linhas:
        d.text((M, base), linha, font=fonte, fill=TINTA, anchor="ls")
        base += entrelinha

    # Resumo, só se couber inteiro (títulos curtos deixam espaço livre)
    if resumo:
        fr = _sans(29, "Regular")
        er = round(fr.size * 1.45)
        linhas_r = _quebrar(resumo, fr, L - 2 * M)
        yr = base - entrelinha + round(fonte.size * 0.3) + 50
        if yr + (len(linhas_r) - 1) * er <= rodape - 86:
            for linha in linhas_r:
                d.text((M, yr), linha, font=fr, fill=CINZA, anchor="ls")
                yr += er

    d.line([M, rodape - 56, L - M, rodape - 56], fill=LINHA, width=2)
    _assinatura(d, M, rodape, 44, "Leia no blog · link na bio", L - 2 * M)
    return img


def _capa_link(titulo: str, categoria: str, chave: str) -> Image.Image:
    L, A, M = 1200, 630, 64
    larg_arte = 430
    img = Image.new("RGB", (L, A), BRANCO)
    _bloco_arte(img, chave, (L - larg_arte - 36, 36, L - 36, A - 36), categoria, raio=28)
    d = ImageDraw.Draw(img)

    largura_txt = L - larg_arte - 36 - 2 * M
    y = 60
    y += _etiqueta(d, M, y, categoria.upper(), 18) + 28
    rodape = A - 54
    caixa_alt = rodape - 66 - y
    fonte, linhas, entrelinha = _titulo_ajustado(titulo, largura_txt, caixa_alt, 52, 28)
    base = y + round(fonte.size * 0.92)
    for linha in linhas:
        d.text((M, base), linha, font=fonte, fill=TINTA, anchor="ls")
        base += entrelinha
    d.line([M, rodape - 50, M + largura_txt, rodape - 50], fill=LINHA, width=2)
    _assinatura(d, M, rodape, 36, "tmcontroladoria.com.br", largura_txt)
    return img


def gerar_capas(titulo: str, categoria: str, resumo: str, pasta: Path) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    chave = pasta.name  # o slug: mesma arte a cada build, artes variadas entre posts
    _capa_link(titulo, categoria, chave).save(pasta / "capa.jpg", quality=86, optimize=True,
                                              progressive=True)
    _instagram(titulo, categoria, resumo, chave).save(pasta / "instagram.jpg", quality=88,
                                                      optimize=True)
