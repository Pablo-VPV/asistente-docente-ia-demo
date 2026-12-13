"""BM25 implementado desde cero, sin dependencias.

Es la primera capa de recuperación del asistente: rápida, transparente y
suficiente para corpus pequeños como la normativa y los apuntes de un
departamento. En el sistema completo se combina con embeddings y un
reranker; aquí se muestra la base, con sus tests.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter

_PALABRA = re.compile(r"[a-z0-9ñ]+")

# Palabras vacías frecuentes en español: sin quitarlas, una consulta como
# «control integrado de plagas» puntúa documentos que solo comparten el «de».
_VACIAS = {
    "a", "al", "con", "de", "del", "el", "en", "es", "la", "las", "lo",
    "los", "o", "para", "por", "que", "se", "su", "un", "una", "y",
}


def normalizar(texto: str) -> list[str]:
    """Minúsculas, sin acentos (salvo la ñ), sin palabras vacías."""
    texto = texto.lower().replace("ñ", "\u0001")
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = texto.replace("\u0001", "ñ")
    return [p for p in _PALABRA.findall(texto) if p not in _VACIAS]


class BM25:
    def __init__(self, documentos: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.tokens = [normalizar(d) for d in documentos]
        self.frecuencias = [Counter(t) for t in self.tokens]
        self.longitudes = [len(t) for t in self.tokens]
        self.media_longitud = (
            sum(self.longitudes) / len(self.longitudes) if self.longitudes else 0.0
        )
        n = len(documentos)
        df: Counter[str] = Counter()
        for tokens in self.tokens:
            df.update(set(tokens))
        # IDF con suavizado, siempre positivo.
        self.idf = {
            termino: math.log(1 + (n - cuenta + 0.5) / (cuenta + 0.5))
            for termino, cuenta in df.items()
        }

    def puntuacion(self, consulta: str, indice: int) -> float:
        terminos = normalizar(consulta)
        if not terminos or self.media_longitud == 0:
            return 0.0
        frecuencias = self.frecuencias[indice]
        longitud = self.longitudes[indice]
        total = 0.0
        for termino in terminos:
            tf = frecuencias.get(termino, 0)
            if tf == 0:
                continue
            idf = self.idf.get(termino, 0.0)
            denominador = tf + self.k1 * (
                1 - self.b + self.b * longitud / self.media_longitud
            )
            total += idf * tf * (self.k1 + 1) / denominador
        return total

    def buscar(self, consulta: str, top_k: int = 5) -> list[tuple[int, float]]:
        """Devuelve (índice, puntuación) ordenado de mayor a menor."""
        puntuaciones = [
            (i, self.puntuacion(consulta, i)) for i in range(len(self.tokens))
        ]
        puntuaciones = [(i, p) for i, p in puntuaciones if p > 0]
        puntuaciones.sort(key=lambda par: (-par[1], par[0]))
        return puntuaciones[:top_k]
