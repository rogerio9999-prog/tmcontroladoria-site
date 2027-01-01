#!/usr/bin/env python3
"""
Procura no blog os artigos mais parecidos com um tema ou com um artigo novo.

Uso:
    python parecidos.py "título provável" "a pergunta que o artigo responde"   antes de escrever
    python parecidos.py posts/AAAA-MM-DD-slug.md                               com o artigo pronto

Mostra os 5 artigos mais próximos, começando pelo mais parecido. Com o artigo pronto, termina com
erro quando ele repete um que já existe (nota a partir de LIMITE).

A nota vai de 0 a 1: compara as palavras dos textos e dá mais peso às que são raras no blog. O
limite foi acertado em 01/01/2027 com 22 pares de artigos repetidos que já tinham sido juntados.
A nota ordena a leitura; quem decide se o tema é o mesmo é quem lê.
"""
from __future__ import annotations

import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

POSTS = Path(__file__).resolve().parent / "posts"
LIMITE = 0.36
MOSTRAR = 5

# Palavras que aparecem em qualquer artigo e não dizem o assunto
COMUNS = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pelo pela pelos pelas para
pra com sem sob sobre entre ate e ou mas que se como quando onde qual quais quem cada mais menos muito muita
muitos ja nao sim so ao aos eh ser sao foi era esta este esse essa isso isto aquele aquela seu sua seus suas
meu minha voce ele ela eles elas lhe me mim tem ter tinha ha haver pode podem deve devem vai vao fica ficam
faz fazer feito entao tambem ainda depois antes todo toda todos todas outro outra outros outras mesmo mesma
mesmos nem apenas cujo ano anos dia dias mes meses empresa empresas exemplo regra regras valor valores artigo
lei art""".split())


def raiz(palavra: str) -> str:
    """Tira o plural, para "notas" e "nota" contarem como a mesma palavra."""
    for plural, singular in (("coes", "cao"), ("soes", "sao"), ("aes", "ao"), ("ais", "al"),
                             ("eis", "el"), ("ois", "ol"), ("ns", "m")):
        if palavra.endswith(plural) and len(palavra) > len(plural) + 2:
            return palavra[:-len(plural)] + singular
    if len(palavra) > 4 and palavra.endswith("es") and palavra[-3] in "rzs":
        return palavra[:-2]
    return palavra[:-1] if len(palavra) > 3 and palavra.endswith("s") else palavra


def palavras(texto: str) -> list[str]:
    sem_acento = "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                         if unicodedata.category(c) != "Mn")
    return [raiz(p) for p in re.findall(r"[a-z0-9]{2,}", sem_acento)
            if p not in COMUNS and not p.isdigit()]


def campo(texto: str, nome: str) -> str:
    m = re.search(rf"(?m)^{nome}: *(.*)$", texto)
    return m.group(1).strip().strip("\"[]") if m else ""


def assunto(titulo: str, resumo: str, tags: str = "", subtitulos: str = "") -> Counter:
    """Do que o artigo trata. O título pesa mais que o resumo, e o resumo, mais que os subtítulos."""
    conta: Counter = Counter()
    for texto, peso in ((titulo, 3), (resumo, 2), (tags, 2), (subtitulos, 1)):
        for p in palavras(texto):
            conta[p] += peso
    return conta


def ler(arquivo: Path) -> dict:
    texto = arquivo.read_text(encoding="utf-8")
    corpo = re.sub(r"\]\([^)]*\)", "]", texto.split("\n---", 1)[-1])
    titulo, resumo = campo(texto, "titulo"), campo(texto, "resumo")
    return {"arquivo": arquivo, "titulo": titulo, "resumo": resumo,
            "assunto": assunto(titulo, resumo, campo(texto, "tags"), " ".join(re.findall(r"(?m)^#+ (.*)$", corpo))),
            "texto": Counter(palavras(f"{titulo} {resumo} {corpo}"))}


def comparador(contagens: list[Counter]):
    """Devolve uma função que dá a nota (0 a 1) entre duas contagens de palavras."""
    em_quantos = Counter(p for c in contagens for p in c)
    def vetor(c: Counter) -> dict[str, float]:
        v = {p: (1 + math.log(n)) * math.log((len(contagens) + 1) / (em_quantos[p] + 0.5)) for p, n in c.items()}
        tamanho = math.sqrt(sum(x * x for x in v.values())) or 1
        return {p: x / tamanho for p, x in v.items()}
    def nota(a: Counter, b: Counter) -> float:
        va, vb = vetor(a), vetor(b)
        return sum(x * vb.get(p, 0) for p, x in va.items())
    return nota


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    novo = Path(sys.argv[1]).resolve() if sys.argv[1].endswith(".md") else None
    if novo and not novo.exists():
        print(f"Arquivo não encontrado: {sys.argv[1]}")
        return 2
    artigos = [ler(f) for f in sorted(POSTS.glob("*.md")) if f.resolve() != novo]
    nota_assunto = comparador([a["assunto"] for a in artigos])
    if novo:
        este = ler(novo)
        nota_texto = comparador([a["texto"] for a in artigos])
        notas = [((nota_assunto(este["assunto"], a["assunto"]) + nota_texto(este["texto"], a["texto"])) / 2, a)
                 for a in artigos]
    else:
        tema = assunto(sys.argv[1], " ".join(sys.argv[2:]))
        notas = [(nota_assunto(tema, a["assunto"]), a) for a in artigos]
    notas.sort(key=lambda n: n[0], reverse=True)

    print(f"Os {MOSTRAR} artigos mais próximos, entre {len(artigos)}:")
    for n, a in notas[:MOSTRAR]:
        print(f"  {n:.2f}  posts/{a['arquivo'].name}\n        {a['titulo']}")
    if not novo:
        print("\nLeia os 5 por inteiro. Se algum já responde à mesma pergunta, descarte o tema e procure outro.")
        return 0
    if notas and notas[0][0] >= LIMITE:
        print(f"\nREPETIDO: nota {notas[0][0]:.2f} (o limite é {LIMITE:.2f}). O blog já tem um artigo sobre isso: "
              "troque o tema.")
        return 1
    print("\nOK: nenhum artigo do blog é parecido demais com este.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
