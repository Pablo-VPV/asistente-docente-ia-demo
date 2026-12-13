"""Demo ejecutable: python -m asistente_docente.cli [consulta]"""

from __future__ import annotations

import sys

from .datos_ejemplo import DOCUMENTOS_EJEMPLO
from .generador import generar_sda
from .retriever import BuscadorDocente


def main() -> None:
    buscador = BuscadorDocente(DOCUMENTOS_EJEMPLO)
    consulta = " ".join(sys.argv[1:]) or "fotosíntesis y ecosistemas"

    print(f"# Consulta: {consulta}\n")
    print("## Fragmentos recuperados con cita\n")
    print(buscador.contexto_para(consulta, top_k=3))
    print("\n---\n")
    print(generar_sda(buscador, tema=consulta, nivel="1.º ESO · Biología y Geología"))


if __name__ == "__main__":
    main()
