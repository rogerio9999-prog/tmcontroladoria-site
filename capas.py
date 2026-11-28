"""Gera as imagens de capa de cada post (usadas pelo build.py).

- capa.jpg       1200x630  : prévia do link (WhatsApp, LinkedIn, Facebook, Google).
- instagram.jpg  1080x1350 : post do feed do Instagram (formato 4:5).

Há 12 estilos (ESTILOS, no fim do arquivo), todos na identidade da TM: verdes, menta,
creme e dourado, título em Playfair Display e textos em DM Sans. Eles combinam 6
composições (bloco, cheio, faixa, moldura, topo e marca d'água) com 5 temas de cor
(claro, creme, escuro, menta e vibrante). O build.py escolhe o estilo de cada post
de modo que os posts do mesmo dia nunca repetem estilo e o rodízio muda a cada dia.
O degradê também varia a cada post (gerado a partir do endereço).

Opcional: fotos em fotos-capa/ (JPG ou PNG, horizontais) entram no lugar do degradê
nas composições que têm bloco de arte, variando entre os posts.

Fontes em fonts/ (licença OFL).
"""
from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent
FONTS = RAIZ / "fonts"
FOTOS = RAIZ / "fotos-capa"

VERDE = (29, 92, 58)            # --green-950
VERDE_NOITE = (20, 64, 41)
MENTA = (232, 245, 237)
MENTA_FORTE = (198, 242, 213)   # --mint-200
CREME = (251, 246, 234)
DOURADO = (220, 190, 120)       # --gold-600
DOURADO_CLARO = (246, 226, 180)  # --gold-400
TINTA = (31, 41, 51)            # --ink
CINZA = (91, 107, 123)          # --slate
BRANCO = (255, 255, 255)

SIMBOLOS = {
    "Reforma Tributária": "%",
    "Simples Nacional": "R$",
    "MEI": "MEI",
    "Prazos e Agenda": "calendario",
    "Pessoa Física": "IR",
    "Trabalhista e Folha": "CLT",
    "Gestão e Controladoria": "grafico",
}


@dataclass(frozen=True)
class Tema:
    fundo: tuple
    titulo: tuple
    texto: tuple
    etiqueta_fundo: tuple
    etiqueta_texto: tuple
    marca: tuple            # cor do "TM"
    linha: tuple
    destaque: tuple         # faixas, molduras
    icone: tuple            # cor do ícone
    icone_acento: tuple
    manchas: tuple          # cores do degradê
    manchas_base: tuple
    escuro: bool = False


VERDES = ((76, 199, 129), (55, 155, 101), (198, 242, 213), (37, 110, 71), (120, 210, 160),
          (246, 226, 180))
DOURADOS = ((246, 226, 180), (236, 214, 160), (198, 242, 213), (220, 190, 120), (250, 238, 210))
NOITE = ((29, 92, 58), (37, 110, 71), (20, 64, 41), (55, 155, 101), (24, 80, 52))

TEMAS = {
    "claro": Tema(BRANCO, TINTA, CINZA, MENTA_FORTE, VERDE, VERDE, (226, 232, 228), VERDE,
                  VERDE, DOURADO, VERDES, MENTA),
    "creme": Tema(CREME, VERDE, (110, 104, 90), DOURADO_CLARO, VERDE, VERDE, (232, 222, 200),
                  DOURADO, VERDE, DOURADO, DOURADOS, CREME),
    "escuro": Tema(VERDE_NOITE, BRANCO, MENTA_FORTE, DOURADO, VERDE_NOITE, BRANCO,
                   (60, 110, 82), DOURADO, BRANCO, DOURADO, NOITE, VERDE_NOITE, escuro=True),
    "menta": Tema(MENTA, VERDE, CINZA, BRANCO, VERDE, VERDE, (205, 228, 213), VERDE,
                  VERDE, DOURADO, VERDES, MENTA),
    "vibrante": Tema((44, 129, 83), BRANCO, (225, 248, 233), BRANCO, VERDE, BRANCO,
                     (120, 190, 150), DOURADO_CLARO, BRANCO, DOURADO_CLARO,
                     ((76, 199, 129), (37, 110, 71), (55, 155, 101), (29, 92, 58), (90, 180, 130)),
                     (44, 129, 83), escuro=True),
}


# --------------------------------------------------------------------------- #
# Fontes e texto
# --------------------------------------------------------------------------- #
@lru_cache(maxsize=None)
def _fonte(nome: str, peso: str, tamanho: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / f"{nome}.ttf"), tamanho)
    f.set_variation_by_name(peso)
    return f


def _serif(tamanho: int, peso: str = "Bold") -> ImageFont.FreeTypeFont:
    return _fonte("PlayfairDisplay", peso, tamanho)


def _sans(tamanho: int, peso: str = "Medium") -> ImageFont.FreeTypeFont:
    return _fonte("DMSans", peso, tamanho)


def _quebrar(texto: str, fonte: ImageFont.FreeTypeFont, largura: float) -> list[str]:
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


def _titulo_ajustado(texto: str, largura: float, altura: float, maior: int, menor: int):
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
    linhas = _quebrar(texto, fonte, largura)[: max(1, int(altura // entrelinha))]
    return fonte, linhas, entrelinha


def _texto(d: ImageDraw.ImageDraw, tema: Tema, x: float, topo: float, largura: float,
           limite: float, titulo: str, resumo: str, maior: int, menor: int,
           resumo_tam: int = 0, centro: bool = False) -> None:
    """Título (e resumo, se couber inteiro) entre 'topo' e 'limite'."""
    fonte, linhas, entrelinha = _titulo_ajustado(titulo, largura, limite - topo, maior, menor)
    ancora, xa = ("ms", x + largura / 2) if centro else ("ls", x)
    base = topo + round(fonte.size * 0.92)
    for linha in linhas:
        d.text((xa, base), linha, font=fonte, fill=tema.titulo, anchor=ancora)
        base += entrelinha
    if resumo and resumo_tam:
        fr = _sans(resumo_tam, "Regular")
        er = round(fr.size * 1.45)
        linhas_r = _quebrar(resumo, fr, largura)
        yr = base - entrelinha + round(fonte.size * 0.3) + round(resumo_tam * 1.7)
        if yr + (len(linhas_r) - 1) * er <= limite:
            for linha in linhas_r:
                d.text((xa, yr), linha, font=fr, fill=tema.texto, anchor=ancora)
                yr += er


def _etiqueta(d: ImageDraw.ImageDraw, tema: Tema, x: float, y: float, texto: str, tam: int,
              centro: bool = False) -> int:
    """Categoria em etiqueta de cantos arredondados. Devolve a altura."""
    f = _sans(tam, "Bold")
    px, py = round(tam * 0.8), round(tam * 0.5)
    w = f.getlength(texto) + 2 * px
    h = tam + 2 * py
    if centro:
        x -= w / 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=tema.etiqueta_fundo)
    d.text((x + px, y + h / 2), texto, font=f, fill=tema.etiqueta_texto, anchor="lm")
    return h


def _assinatura(d: ImageDraw.ImageDraw, tema: Tema, x: float, y: float, tam: int,
                direita: str, largura: float, centro: bool = False) -> None:
    """'TM.' com o ponto dourado e 'CONTROLADORIA'; texto à direita (ou tudo centralizado)."""
    tm = _serif(tam)
    pequena = _sans(round(tam * 0.34), "SemiBold")
    r = max(3, round(tam * 0.09))
    larg_tm = tm.getlength("TM") + r * 2.5 + round(tam * 0.4) + pequena.getlength("CONTROLADORIA")
    if centro:
        x = x + largura / 2 - larg_tm / 2
    d.text((x, y), "TM", font=tm, fill=tema.marca, anchor="ls")
    fim = x + tm.getlength("TM")
    d.ellipse([fim + r * 0.5, y - 2 * r, fim + r * 2.5, y], fill=DOURADO)
    d.text((fim + r * 2.5 + round(tam * 0.4), y - round(tam * 0.05)), "CONTROLADORIA",
           font=pequena, fill=tema.texto, anchor="ls")
    if not centro and direita:
        d.text((x + largura, y - round(tam * 0.05)), direita, font=_sans(round(tam * 0.4)),
               fill=tema.texto, anchor="rs")


# --------------------------------------------------------------------------- #
# Arte: degradê, ícones, fotos
# --------------------------------------------------------------------------- #
@lru_cache(maxsize=None)
def _lista_fotos() -> tuple[Path, ...]:
    if not FOTOS.is_dir():
        return ()
    return tuple(sorted(p for p in FOTOS.iterdir()
                        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}))


def _foto(chave: str, tamanho: tuple[int, int]) -> Image.Image | None:
    fotos = _lista_fotos()
    if not fotos:
        return None
    indice = int(hashlib.md5(chave.encode("utf-8")).hexdigest(), 16) % len(fotos)
    foto = ImageOps.exif_transpose(Image.open(fotos[indice])).convert("RGB")
    return ImageOps.fit(foto, tamanho, Image.Resampling.LANCZOS, centering=(0.5, 0.45))


def _degrade(chave: str, tamanho: tuple[int, int], tema: Tema) -> Image.Image:
    """Manchas de cor grandes e desfocadas: cada post tem uma combinação própria."""
    w, h = tamanho
    rnd = random.Random(chave)
    pw, ph = max(1, w // 6), max(1, h // 6)
    base = Image.new("RGB", (pw, ph), tema.manchas_base)
    d = ImageDraw.Draw(base)
    for cor in rnd.sample(list(tema.manchas), 4):
        r = rnd.uniform(0.35, 0.6) * max(pw, ph)
        cx, cy = rnd.uniform(-0.1, 1.1) * pw, rnd.uniform(-0.1, 1.1) * ph
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor)
    base = base.filter(ImageFilter.GaussianBlur(max(pw, ph) / 4.5))
    return base.resize((w, h), Image.Resampling.BICUBIC)


def _icone(d: ImageDraw.ImageDraw, cx: float, cy: float, lado: float, simbolo: str,
           cor: tuple, acento: tuple) -> None:
    """Símbolo da categoria centrado em (cx, cy), dentro de um quadrado de 'lado'."""
    t = max(3, round(lado * 0.07))
    if simbolo == "calendario":
        x0, y0, x1, y1 = cx - lado * 0.42, cy - lado * 0.36, cx + lado * 0.42, cy + lado * 0.42
        d.rounded_rectangle([x0, y0, x1, y1], radius=lado * 0.09, outline=cor, width=t)
        d.line([x0, y0 + lado * 0.2, x1, y0 + lado * 0.2], fill=cor, width=t)
        for fx in (0.3, 0.7):
            x = x0 + (x1 - x0) * fx
            d.line([x, y0 - lado * 0.1, x, y0 + lado * 0.07], fill=cor, width=t)
        r = lado * 0.045
        for i in range(3):
            for j in range(2):
                px = x0 + (x1 - x0) * (0.25 + 0.25 * i)
                py = y0 + lado * 0.38 + j * lado * 0.2
                d.ellipse([px - r, py - r, px + r, py + r], fill=acento if (i, j) == (2, 1) else cor)
    elif simbolo == "grafico":
        base_y = cy + lado * 0.38
        larg = lado * 0.17
        for i, alt in enumerate((0.35, 0.55, 0.8)):
            x = cx - lado * 0.36 + i * lado * 0.27
            d.rounded_rectangle([x, base_y - lado * alt, x + larg, base_y], radius=larg * 0.3,
                                fill=acento if i == 2 else cor)
        d.line([cx - lado * 0.45, base_y + t, cx + lado * 0.45, base_y + t], fill=cor, width=t)
    else:
        tam = round(lado * {1: 0.8, 2: 0.56}.get(len(simbolo), 0.42))
        d.text((cx, cy), simbolo, font=_sans(tam, "Bold"), fill=cor, anchor="mm")


def _vidro(img: Image.Image, tema: Tema, cx: float, cy: float, lado: int, categoria: str,
           cor_icone: tuple | None = None) -> None:
    """Quadro translúcido com o ícone da categoria."""
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(camada)
    claro_sobre_escuro = cor_icone == BRANCO or (cor_icone is None and tema.escuro)
    preenchimento = (255, 255, 255, 45) if claro_sobre_escuro else (255, 255, 255, 175)
    dc.rounded_rectangle([cx - lado / 2, cy - lado / 2, cx + lado / 2, cy + lado / 2],
                         radius=lado // 5, fill=preenchimento,
                         outline=(255, 255, 255, 120 if claro_sobre_escuro else 230),
                         width=max(2, lado // 90))
    base = img.convert("RGBA")
    img.paste(Image.alpha_composite(base, camada).convert("RGB"))
    cor = cor_icone or (BRANCO if tema.escuro else VERDE)
    _icone(ImageDraw.Draw(img), cx, cy, lado * 0.62, SIMBOLOS.get(categoria, "%"), cor,
           tema.icone_acento)


def _bloco(img: Image.Image, tema: Tema, chave: str, caixa: tuple, categoria: str, raio: int,
           vidro: bool = True) -> None:
    """Bloco de cantos arredondados com foto (se houver) ou degradê e ícone."""
    x0, y0, x1, y1 = (round(v) for v in caixa)
    w, h = x1 - x0, y1 - y0
    arte = _foto(chave, (w, h))
    com_foto = arte is not None
    if not com_foto:
        arte = _degrade(chave, (w, h), tema)
    mascara = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, w - 1, h - 1], radius=raio, fill=255)
    img.paste(arte, (x0, y0), mascara)
    if vidro and not com_foto:
        _vidro(img, tema, x0 + w / 2, y0 + h / 2, round(min(w, h) * 0.42), categoria,
               BRANCO if tema.escuro else VERDE)


# --------------------------------------------------------------------------- #
# Composições. Cada uma desenha os dois formatos: retrato (Instagram) e paisagem (link).
# --------------------------------------------------------------------------- #
def _c_bloco(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Bloco de arte em cima (ou à direita) e texto no fundo liso."""
    if retrato:
        M = 84
        _bloco(img, tema, chave, (48, 48, W - 48, 610), categoria, 40)
        d = ImageDraw.Draw(img)
        y = 668 + _etiqueta(d, tema, M, 668, categoria.upper(), 24) + 38
        _texto(d, tema, M, y, W - 2 * M, H - 160, titulo, resumo, 78, 42, 29)
        d.line([M, H - 130, W - M, H - 130], fill=tema.linha, width=2)
        _assinatura(d, tema, M, H - 74, 44, "Leia no blog · link na bio", W - 2 * M)
    else:
        M, larg = 64, 430
        _bloco(img, tema, chave, (W - larg - 36, 36, W - 36, H - 36), categoria, 28)
        d = ImageDraw.Draw(img)
        lt = W - larg - 36 - 2 * M
        y = 60 + _etiqueta(d, tema, M, 60, categoria.upper(), 18) + 28
        _texto(d, tema, M, y, lt, H - 120, titulo, "", 52, 28)
        d.line([M, H - 104, M + lt, H - 104], fill=tema.linha, width=2)
        _assinatura(d, tema, M, H - 54, 36, "tmcontroladoria.com.br", lt)


def _c_cheio(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Fundo inteiro (degradê no tema vibrante), título grande e ícone pequeno no canto."""
    if tema.manchas_base == tema.fundo and tema.escuro:
        img.paste(_degrade(chave, (W, H), tema))
    else:  # brilho suave num canto
        brilho = _degrade(chave, (W, H), tema)
        img.paste(Image.blend(Image.new("RGB", (W, H), tema.fundo), brilho, 0.35))
    d = ImageDraw.Draw(img)
    M = 84 if retrato else 64
    lado = 150 if retrato else 104
    topo = 96 if retrato else 56
    _vidro(img, tema, W - M - lado / 2, topo + lado / 2, lado, categoria)
    d = ImageDraw.Draw(img)
    _etiqueta(d, tema, M, topo + lado / 2 - (24 if retrato else 18), categoria.upper(),
              24 if retrato else 18)
    # filete dourado curto antes do título
    y = topo + lado + (70 if retrato else 34)
    d.rounded_rectangle([M, y, M + (90 if retrato else 64), y + (8 if retrato else 6)], radius=4,
                        fill=DOURADO)
    y += 44 if retrato else 30
    if retrato:
        _texto(d, tema, M, y, W - 2 * M, H - 170, titulo, resumo, 96, 48, 30)
        _assinatura(d, tema, M, H - 84, 44, "Leia no blog · link na bio", W - 2 * M)
    else:
        _texto(d, tema, M, y, W - 2 * M, H - 110, titulo, "", 72, 30)
        _assinatura(d, tema, M, H - 50, 34, "tmcontroladoria.com.br", W - 2 * M)


def _c_faixa(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Faixa vertical colorida à esquerda com o ícone; texto ao lado."""
    larg = 300 if retrato else 330
    ouro = Tema(CREME, VERDE, CINZA, BRANCO, VERDE, VERDE, CREME, DOURADO, VERDE, VERDE,
                ((236, 210, 150), (246, 226, 180), (220, 190, 120), (250, 236, 200)), (240, 218, 165))
    faixa = _degrade(chave, (larg, H), TEMAS["escuro"] if tema.destaque == VERDE else ouro)
    img.paste(faixa, (0, 0))
    d = ImageDraw.Draw(img)
    escura = tema.destaque == VERDE
    cor_icone = BRANCO if escura else VERDE
    lado = 170 if retrato else 150
    _vidro(img, TEMAS["escuro"] if escura else TEMAS["creme"], larg / 2,
           (330 if retrato else H / 2), lado, categoria, cor_icone)
    d = ImageDraw.Draw(img)
    if retrato:  # categoria escrita na vertical, na parte de baixo da faixa
        f = _sans(26, "Bold")
        tx = categoria.upper()
        camada = Image.new("RGBA", (round(f.getlength(tx)) + 10, 40), (0, 0, 0, 0))
        ImageDraw.Draw(camada).text((0, 20), tx, font=f, fill=BRANCO if escura else VERDE, anchor="lm")
        camada = camada.rotate(90, expand=True)
        img.paste(camada, (round(larg / 2 - camada.width / 2), H - 96 - camada.height), camada)
        d = ImageDraw.Draw(img)
    x = larg + (70 if retrato else 56)
    lt = W - x - (70 if retrato else 56)
    if retrato:
        y = 120
        y += _etiqueta(d, tema, x, y, "BLOG TM", 22) + 46
        _texto(d, tema, x, y, lt, H - 170, titulo, resumo, 80, 40, 28)
        d.line([x, H - 130, x + lt, H - 130], fill=tema.linha, width=2)
        _assinatura(d, tema, x, H - 74, 40, "link na bio", lt)
    else:
        y = 60 + _etiqueta(d, tema, x, 60, categoria.upper(), 18) + 28
        _texto(d, tema, x, y, lt, H - 120, titulo, "", 58, 26)
        d.line([x, H - 104, x + lt, H - 104], fill=tema.linha, width=2)
        _assinatura(d, tema, x, H - 54, 34, "tmcontroladoria.com.br", lt)


def _c_moldura(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Composição centralizada dentro de uma moldura fina."""
    m = 44 if retrato else 30
    d.rounded_rectangle([m, m, W - m, H - m], radius=28 if retrato else 20,
                        outline=tema.destaque if tema.escuro else DOURADO, width=3)
    cx = W / 2
    if retrato:
        _icone(d, cx, 230, 130, SIMBOLOS.get(categoria, "%"), tema.icone, tema.icone_acento)
        y = 330 + _etiqueta(d, tema, cx, 330, categoria.upper(), 24, centro=True) + 50
        _texto(d, tema, 120, y, W - 240, H - 210, titulo, resumo, 84, 42, 29, centro=True)
        _assinatura(d, tema, 0, H - 110, 44, "", W, centro=True)
    else:
        _icone(d, cx, 108, 74, SIMBOLOS.get(categoria, "%"), tema.icone, tema.icone_acento)
        y = 166 + _etiqueta(d, tema, cx, 166, categoria.upper(), 18, centro=True) + 26
        _texto(d, tema, 110, y, W - 220, H - 110, titulo, "", 62, 26, centro=True)
        _assinatura(d, tema, 0, H - 62, 34, "", W, centro=True)


def _c_topo(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Cabeçalho largo em degradê com categoria e ícone; título no fundo liso."""
    alt = 440 if retrato else 220
    img.paste(_degrade(chave, (W, alt), TEMAS["escuro"] if not tema.escuro else TEMAS["vibrante"]),
              (0, 0))
    d = ImageDraw.Draw(img)
    M = 84 if retrato else 64
    lado = 190 if retrato else 120
    _vidro(img, TEMAS["escuro"], W - M - lado / 2, alt / 2, lado, categoria, BRANCO)
    d = ImageDraw.Draw(img)
    branco = TEMAS["claro"]
    et = Tema(branco.fundo, branco.titulo, branco.texto, BRANCO, VERDE, VERDE, branco.linha,
              VERDE, VERDE, DOURADO, VERDES, MENTA)
    _etiqueta(d, et, M, alt / 2 - (24 if retrato else 18), categoria.upper(), 24 if retrato else 18)
    if retrato:
        _texto(d, tema, M, alt + 70, W - 2 * M, H - 170, titulo, resumo, 82, 42, 29)
        d.line([M, H - 130, W - M, H - 130], fill=tema.linha, width=2)
        _assinatura(d, tema, M, H - 74, 44, "Leia no blog · link na bio", W - 2 * M)
    else:
        _texto(d, tema, M, alt + 34, W - 2 * M, H - 100, titulo, "", 66, 26)
        _assinatura(d, tema, M, H - 44, 32, "tmcontroladoria.com.br", W - 2 * M)


def _c_marca(img, d, tema, W, H, titulo, categoria, resumo, chave, retrato):
    """Ícone gigante e clarinho no canto, como marca d'água; título grande no alto."""
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(camada)
    tom = (255, 255, 255, 26) if tema.escuro else tema.destaque + (20,)
    lado = W * (0.85 if retrato else 0.5)
    _icone(dc, W - lado * 0.32, H - lado * 0.3, lado, SIMBOLOS.get(categoria, "%"), tom, tom)
    img.paste(Image.alpha_composite(img.convert("RGBA"), camada).convert("RGB"))
    d = ImageDraw.Draw(img)
    M = 84 if retrato else 64
    if retrato:
        y = 110 + _etiqueta(d, tema, M, 110, categoria.upper(), 24) + 56
        _texto(d, tema, M, y, W - 2 * M - 40, H - 300, titulo, resumo, 92, 46, 30)
        _assinatura(d, tema, M, H - 84, 44, "", W - 2 * M)
    else:
        y = 56 + _etiqueta(d, tema, M, 56, categoria.upper(), 18) + 28
        _texto(d, tema, M, y, W * 0.62, H - 110, titulo, "", 64, 28)
        _assinatura(d, tema, M, H - 50, 34, "", W - 2 * M)


# (composição, tema). A ordem importa só para o rodízio.
ESTILOS = [
    (_c_bloco, "claro"),
    (_c_cheio, "escuro"),
    (_c_faixa, "creme"),
    (_c_moldura, "menta"),
    (_c_topo, "claro"),
    (_c_marca, "creme"),
    (_c_cheio, "vibrante"),
    (_c_bloco, "creme"),
    (_c_faixa, "claro"),
    (_c_moldura, "escuro"),
    (_c_marca, "menta"),
    (_c_topo, "creme"),
]


def _desenhar(estilo: int, W: int, H: int, titulo: str, categoria: str, resumo: str,
              chave: str) -> Image.Image:
    composicao, nome_tema = ESTILOS[estilo % len(ESTILOS)]
    tema = TEMAS[nome_tema]
    img = Image.new("RGB", (W, H), tema.fundo)
    composicao(img, ImageDraw.Draw(img), tema, W, H, titulo, categoria, resumo, chave, H > W)
    return img


def gerar_capas(titulo: str, categoria: str, resumo: str, pasta: Path,
                estilo: int | None = None) -> None:
    pasta.mkdir(parents=True, exist_ok=True)
    chave = pasta.name  # o slug: mesma arte a cada build
    if estilo is None:
        estilo = int(hashlib.md5(chave.encode("utf-8")).hexdigest(), 16) % len(ESTILOS)
    _desenhar(estilo, 1200, 630, titulo, categoria, "", chave).save(
        pasta / "capa.jpg", quality=86, optimize=True, progressive=True)
    _desenhar(estilo, 1080, 1350, titulo, categoria, resumo, chave).save(
        pasta / "instagram.jpg", quality=88, optimize=True)
