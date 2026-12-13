"""Troceado estructural de documentos Markdown.

En un RAG docente, trocear por tamaño fijo rompe el contexto: un criterio
de evaluación separado de su encabezado deja de saber a qué materia y curso
pertenece. Este chunker corta por encabezados y conserva la ruta de
encabezados de cada fragmento, para que la cita siempre diga de dónde sale.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Fragmento:
    documento: str
    ruta: tuple[str, ...]  # encabezados, de mayor a menor nivel
    texto: str
    orden: int

    @property
    def cita(self) -> str:
        ruta = " > ".join(self.ruta) if self.ruta else "(sin encabezado)"
        return f"[{self.documento} · {ruta}]"

    @property
    def texto_indexable(self) -> str:
        # Los encabezados también se indexan: una búsqueda por el nombre del
        # criterio o del bloque debe encontrar sus fragmentos.
        return " ".join(self.ruta) + "\n" + self.texto


_ENCABEZADO = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def trocear_markdown(documento: str, texto: str, max_palabras: int = 220) -> list[Fragmento]:
    """Divide un documento Markdown en fragmentos con su ruta de encabezados.

    Las secciones más largas que ``max_palabras`` se parten por párrafos,
    conservando la misma ruta.
    """
    fragmentos: list[Fragmento] = []
    ruta: list[str] = []
    niveles: list[int] = []
    parrafos: list[str] = []
    lineas_parrafo: list[str] = []

    def cerrar_parrafo() -> None:
        if lineas_parrafo:
            parrafos.append(" ".join(lineas_parrafo))
            lineas_parrafo.clear()

    def volcar() -> None:
        cerrar_parrafo()
        if not parrafos:
            return
        bloque = "\n\n".join(parrafos).strip()
        parrafos.clear()
        if not bloque:
            return
        # Partir bloques largos por párrafos sin perder la ruta.
        trozos: list[str] = []
        actual: list[str] = []
        palabras = 0
        for parrafo in bloque.split("\n\n"):
            n = len(parrafo.split())
            if actual and palabras + n > max_palabras:
                trozos.append("\n\n".join(actual))
                actual, palabras = [], 0
            actual.append(parrafo)
            palabras += n
        if actual:
            trozos.append("\n\n".join(actual))
        for trozo in trozos:
            fragmentos.append(
                Fragmento(
                    documento=documento,
                    ruta=tuple(ruta),
                    texto=trozo,
                    orden=len(fragmentos),
                )
            )

    for linea in texto.splitlines():
        coincidencia = _ENCABEZADO.match(linea)
        if coincidencia:
            volcar()
            nivel = len(coincidencia.group(1))
            titulo = coincidencia.group(2)
            while niveles and niveles[-1] >= nivel:
                niveles.pop()
                ruta.pop()
            niveles.append(nivel)
            ruta.append(titulo)
        elif linea.strip():
            lineas_parrafo.append(linea.strip())
        else:
            cerrar_parrafo()

    volcar()
    return fragmentos
