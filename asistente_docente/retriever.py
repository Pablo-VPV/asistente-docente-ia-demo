"""Recuperación con citas sobre una colección de documentos."""

from __future__ import annotations

from dataclasses import dataclass

from .bm25 import BM25
from .chunker import Fragmento, trocear_markdown


@dataclass(frozen=True)
class Resultado:
    fragmento: Fragmento
    puntuacion: float

    def como_cita(self) -> str:
        return f"{self.fragmento.cita} {self.fragmento.texto}"


class BuscadorDocente:
    """Indexa documentos Markdown y responde consultas con fragmentos citados."""

    def __init__(self, documentos: dict[str, str]):
        self.fragmentos: list[Fragmento] = []
        for nombre, texto in documentos.items():
            self.fragmentos.extend(trocear_markdown(nombre, texto))
        self.bm25 = BM25([f.texto_indexable for f in self.fragmentos])

    def buscar(self, consulta: str, top_k: int = 3) -> list[Resultado]:
        return [
            Resultado(self.fragmentos[i], puntuacion)
            for i, puntuacion in self.bm25.buscar(consulta, top_k=top_k)
        ]

    def contexto_para(self, consulta: str, top_k: int = 3) -> str:
        """Contexto citado, listo para dárselo a un modelo de lenguaje.

        La regla del sistema completo es «wiki primero y siempre con cita»:
        si algo no está en el contexto, el asistente debe decirlo en lugar
        de inventarlo.
        """
        resultados = self.buscar(consulta, top_k=top_k)
        if not resultados:
            return "(sin resultados en la base documental)"
        return "\n\n".join(r.como_cita() for r in resultados)
