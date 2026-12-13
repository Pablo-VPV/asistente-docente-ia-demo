import unittest

from asistente_docente.bm25 import BM25, normalizar
from asistente_docente.chunker import trocear_markdown


class TestChunker(unittest.TestCase):
    def test_conserva_ruta_de_encabezados(self):
        texto = "# Materia\n\n## Curso\n\n### Criterio 1\n\nTexto del criterio.\n"
        fragmentos = trocear_markdown("doc.md", texto)
        self.assertEqual(len(fragmentos), 1)
        self.assertEqual(fragmentos[0].ruta, ("Materia", "Curso", "Criterio 1"))
        self.assertIn("Criterio 1", fragmentos[0].cita)

    def test_secciones_hermanas_no_se_mezclan(self):
        texto = "# A\n\nPrimero.\n\n# B\n\nSegundo.\n"
        fragmentos = trocear_markdown("doc.md", texto)
        self.assertEqual([f.ruta for f in fragmentos], [("A",), ("B",)])

    def test_bloque_largo_se_parte_conservando_ruta(self):
        parrafo = " ".join(["palabra"] * 100)
        texto = f"# Tema\n\n{parrafo}\n\n{parrafo}\n\n{parrafo}\n"
        fragmentos = trocear_markdown("doc.md", texto, max_palabras=120)
        self.assertGreater(len(fragmentos), 1)
        self.assertTrue(all(f.ruta == ("Tema",) for f in fragmentos))


class TestBM25(unittest.TestCase):
    def test_normalizar_quita_acentos_y_conserva_enie(self):
        # Sin acentos, conservando la ñ y sin palabras vacías («y»).
        self.assertEqual(normalizar("Fotosíntesis y año"), ["fotosintesis", "año"])

    def test_documento_relevante_primero(self):
        bm25 = BM25(
            [
                "la fotosíntesis produce oxígeno en las plantas",
                "las rocas volcánicas de Canarias son basálticas",
                "el riego por goteo ahorra agua en el cultivo",
            ]
        )
        resultados = bm25.buscar("fotosíntesis plantas oxígeno")
        self.assertEqual(resultados[0][0], 0)

    def test_sin_coincidencias_devuelve_vacio(self):
        bm25 = BM25(["uno dos tres"])
        self.assertEqual(bm25.buscar("xilófono"), [])


if __name__ == "__main__":
    unittest.main()
