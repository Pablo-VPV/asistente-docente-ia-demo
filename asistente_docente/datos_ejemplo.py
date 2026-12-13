"""Documentos de ejemplo, inventados para la demo.

Imitan la forma de una wiki docente (normativa resumida, criterios y
contenidos), pero los códigos de criterio y los textos son ficticios. En
el sistema real, esta capa se alimenta de la normativa oficial vigente
(LOMLOE y la autonómica de Canarias) y de la wiki del departamento, y
cualquier documento generado debe contrastarse con la fuente oficial.
"""

DOCUMENTOS_EJEMPLO: dict[str, str] = {
    "criterios-ejemplo.md": """# Criterios de evaluación (ejemplo ficticio)

## Biología y Geología · 1.º ESO

### CE-EJ1 · Método científico
Formular preguntas investigables, diseñar experimentos sencillos con
variables controladas y comunicar resultados con tablas y gráficas.

### CE-EJ2 · Ecosistemas
Explicar las relaciones entre los seres vivos y su medio en ecosistemas
cercanos, identificando productores, consumidores y descomponedores.

## Biología y Geología · 3.º ESO

### CE-EJ3 · Nutrición vegetal
Relacionar la fotosíntesis con la obtención de materia orgánica y con el
papel de las plantas como productores en los ecosistemas.

## FP Agraria · Sanidad vegetal

### CE-EJ4 · Control integrado de plagas
Identificar plagas y enfermedades frecuentes, valorar umbrales de daño y
proponer medidas de control integrado priorizando métodos biológicos y
culturales frente a tratamientos químicos.
""",
    "contenidos-ejemplo.md": """# Contenidos (ejemplo)

## Fotosíntesis
La fotosíntesis convierte luz, agua y dióxido de carbono en materia
orgánica y oxígeno. En el laboratorio se puede comprobar el desprendimiento
de oxígeno de una planta acuática iluminada y medir cómo cambia con la
intensidad de luz.

## Ecosistemas de Canarias
Los ecosistemas canarios incluyen la laurisilva, el pinar y el cardonal
tabaibal. Cada uno tiene especies adaptadas a la humedad, la altitud y la
aridez, y varios endemismos que solo existen en las islas.

## Plagas frecuentes en cultivos
La mosca blanca, los pulgones y la cochinilla son plagas habituales en
cultivos hortícolas. Sus enemigos naturales, como mariquitas y avispas
parasitoides, forman parte del control biológico.
""",
    "metodologia-ejemplo.md": """# Metodología (ejemplo)

## Situaciones de aprendizaje
Una situación de aprendizaje parte de un reto cercano al alumnado, se
desarrolla en varias sesiones con productos intermedios y termina con un
producto final evaluable con rúbrica.

## Diseño Universal para el Aprendizaje
Ofrecer la información en varios formatos, permitir distintas formas de
expresión y mantener la implicación con opciones de elección y niveles de
apoyo graduados.
""",
}
