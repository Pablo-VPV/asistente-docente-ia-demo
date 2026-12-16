# Asistente Docente IA · Demo

Proyecto en desarrollo. Demo en Python, sin dependencias, de la capa de
recuperación de un asistente docente centrado en la normativa educativa.
El objetivo del asistente es auditar programaciones didácticas, ayudar a
ajustarlas a la normativa vigente y resolver dudas sobre temarios y
normativa **con citas a las fuentes**; como apoyo, también puede preparar
el esqueleto de una Situación de Aprendizaje. Esta demo pública muestra la
base que lo hace posible: troceado estructural de documentos y búsqueda
BM25 implementada desde cero.

> ⚠️ **Documentos de ejemplo inventados.** Los criterios (CE-EJ1…CE-EJ4) y
> los textos son ficticios e imitan solo la forma de una wiki docente. No
> contienen normativa real ni datos de alumnado o de ningún centro. En el
> sistema completo, esta capa se alimenta de la normativa oficial vigente
> (LOMLOE y la autonómica de Canarias) y de la wiki del departamento, y
> todo documento generado debe contrastarse con la fuente oficial.

## Licencia

El código, las pruebas y la documentación original de esta demo se
distribuyen bajo la [licencia Apache 2.0](LICENSE). Puedes usarlos,
modificarlos y distribuirlos, también con fines comerciales, conforme a
sus términos. El archivo [NOTICE](NOTICE) recoge la autoría.

Los documentos de ejemplo son ficticios. Si alimentas el sistema con
normativa oficial o documentos de un centro, esos textos conservan las
condiciones de sus fuentes.

## El problema

Un asistente docente genérico inventa criterios, mezcla cursos y cita
normativa que no existe. La solución no es un prompt más largo: es que el
sistema **recupere primero de una base documental controlada y cite cada
fragmento**, para que el docente pueda comprobar de dónde sale cada cosa.

## Hacia dónde va

- **Auditoría de programaciones didácticas**: contrastar una programación
  con la normativa vigente y señalar qué hay que ajustar, citando la
  fuente de cada observación.
- **Consultas sobre temarios y normativa**: responder solo desde la base
  documental controlada, con la cita visible.
- **Apoyo a Situaciones de Aprendizaje**: usar ese mismo contexto citado
  para prepararlas, sin inventar criterios.

La demo actual implementa la recuperación con citas y el generador de
esqueleto de SdA; la auditoría es la siguiente capa en desarrollo.

## Qué hace esta demo

- **Chunker estructural**: corta los documentos Markdown por encabezados
  y conserva la ruta completa de cada fragmento
  (`materia > curso > criterio`), en lugar de trocear por tamaño fijo y
  perder el contexto.
- **BM25 desde cero**: normalización del español (acentos, ñ, palabras
  vacías), IDF con suavizado y puntuación clásica, con tests.
- **Recuperación con citas**: cada resultado dice documento y ruta de
  encabezados. Si no hay resultados, lo dice en lugar de inventar.
- **Generador de SdA**: monta el esqueleto de una Situación de
  Aprendizaje (reto, criterios recuperados, contenidos, secuencia de
  sesiones, rúbrica, DUA y fuentes) a partir del contexto citado.

## Ejecutarla

Solo Python 3.10+:

```bash
python -m asistente_docente.cli "control integrado de plagas"
```

Salida de ejemplo (extracto):

```text
[criterios-ejemplo.md · … > FP Agraria · Sanidad vegetal > CE-EJ4 ·
Control integrado de plagas] Identificar plagas y enfermedades
frecuentes, valorar umbrales de daño y proponer medidas de control
integrado priorizando métodos biológicos y culturales…
```

## Tests

```bash
python -m unittest discover -s tests -v
```

12 tests cubren el chunker (rutas de encabezados, secciones hermanas,
bloques largos), BM25 (normalización, relevancia, sin resultados) y el
generador (estructura completa, fuentes y aviso de revisar normativa).

## Estructura

```text
asistente_docente/
  chunker.py         Troceado por encabezados con ruta y cita
  bm25.py            BM25 desde cero, normalización del español
  retriever.py       Búsqueda y contexto citado
  generador.py       Esqueleto de Situación de Aprendizaje con fuentes
  datos_ejemplo.py   Documentos ficticios de demostración
  cli.py             Demo ejecutable
tests/
  test_chunker_bm25.py
  test_retriever_generador.py
```

## El sistema completo (privado)

Esta demo es la vitrina recortada de un proyecto mayor que uso en privado:
wiki docente como fuente de verdad, RAG local con ChromaDB y embeddings,
reranker, generadores de Situaciones de Aprendizaje, rúbricas y exámenes,
y sincronización con Google Workspace. La base documental real y la
configuración no se publican.

## Por qué este proyecto

Soy profesor de Biología y Geología (máster UNIR, 2025, prácticas en
secundaria) y biólogo con 18 años de experiencia agroalimentaria. Este
proyecto une docencia, normativa educativa española y canaria, e IA
aplicada con trazabilidad: el asistente propone, pero cada afirmación
lleva su fuente y el docente decide.

## Autor

Pablo Villalba Viera · Tenerife, Canarias ·
[LinkedIn](https://www.linkedin.com/in/pablo-villalba-viera-58824945/)
