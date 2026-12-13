"""Generador de esqueleto de Situación de Aprendizaje (SdA).

No sustituye al docente ni a un modelo de lenguaje: monta la estructura
con el contexto recuperado y citado, para que el profesor la complete.
La idea que demuestra es la trazabilidad: cada bloque del documento dice
de qué fragmento de la base documental sale.
"""

from __future__ import annotations

from .retriever import BuscadorDocente


def generar_sda(
    buscador: BuscadorDocente,
    tema: str,
    nivel: str,
    sesiones: int = 4,
) -> str:
    resultados = buscador.buscar(tema, top_k=3)
    criterios = [r for r in resultados if "criterios" in r.fragmento.documento]
    contenidos = [r for r in resultados if "contenidos" in r.fragmento.documento]

    lineas = [
        f"# Situación de Aprendizaje · {tema}",
        "",
        f"- Nivel: {nivel}",
        f"- Sesiones previstas: {sesiones}",
        "- Estado: borrador generado con la demo; revisar y completar por "
        "el docente, contrastando la normativa oficial vigente.",
        "",
        "## Reto inicial",
        "",
        f"Pregunta guía propuesta: ¿cómo podemos explicar y aplicar "
        f"«{tema}» en nuestro entorno cercano?",
        "",
        "## Criterios de evaluación relacionados (recuperados)",
        "",
    ]
    if criterios:
        for r in criterios:
            lineas.append(f"- {r.fragmento.texto} {r.fragmento.cita}")
    else:
        lineas.append("- (sin criterios recuperados para este tema)")

    lineas += ["", "## Contenidos de apoyo (recuperados)", ""]
    if contenidos:
        for r in contenidos:
            lineas.append(f"- {r.fragmento.texto} {r.fragmento.cita}")
    else:
        lineas.append("- (sin contenidos recuperados para este tema)")

    lineas += ["", "## Secuencia de sesiones", ""]
    fases = [
        "Activación: reto inicial y conocimientos previos.",
        "Investigación: búsqueda guiada y trabajo con fuentes citadas.",
        "Creación: producto intermedio en equipo con revisión entre iguales.",
        "Comunicación: producto final, rúbrica y autoevaluación.",
    ]
    for i in range(sesiones):
        fase = fases[min(i, len(fases) - 1)]
        lineas.append(f"{i + 1}. Sesión {i + 1}: {fase}")

    lineas += [
        "",
        "## Evaluación",
        "",
        "| Aspecto | Inicial | En proceso | Logrado |",
        "|---|---|---|---|",
        "| Comprensión del tema | Ideas sueltas | Explica con apoyo | "
        "Explica y aplica a un caso nuevo |",
        "| Trabajo con fuentes | Copia sin citar | Cita algunas fuentes | "
        "Contrasta y cita todas las fuentes |",
        "| Producto final | Incompleto | Completo con ayuda | "
        "Completo, claro y revisado |",
        "",
        "## Atención a la diversidad (DUA)",
        "",
        "- Información en texto, esquema visual y audio.",
        "- Producto final elegible: informe, presentación o maqueta.",
        "- Apoyos graduados: guion de preguntas, banco de vocabulario y "
        "ampliación para quien termine antes.",
        "",
        "## Fuentes utilizadas",
        "",
    ]
    if resultados:
        for r in resultados:
            lineas.append(f"- {r.fragmento.cita}")
    else:
        lineas.append("- Ninguna: ampliar la base documental antes de generar.")

    lineas.append("")
    return "\n".join(lineas)
