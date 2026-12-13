import unittest

from asistente_docente.datos_ejemplo import DOCUMENTOS_EJEMPLO
from asistente_docente.generador import generar_sda
from asistente_docente.retriever import BuscadorDocente


class TestBuscador(unittest.TestCase):
    def setUp(self):
        self.buscador = BuscadorDocente(DOCUMENTOS_EJEMPLO)

    def test_busca_fotosintesis_con_cita(self):
        resultados = self.buscador.buscar("fotosíntesis oxígeno plantas")
        self.assertTrue(resultados)
        self.assertIn("Fotosíntesis", resultados[0].fragmento.cita)

    def test_busca_control_de_plagas(self):
        resultados = self.buscador.buscar("control integrado de plagas biológico")
        citas = " ".join(r.fragmento.cita for r in resultados)
        self.assertIn("CE-EJ4", citas)

    def test_contexto_incluye_citas(self):
        contexto = self.buscador.contexto_para("ecosistemas de Canarias")
        self.assertIn("[contenidos-ejemplo.md", contexto)

    def test_consulta_sin_resultados(self):
        self.assertEqual(
            self.buscador.contexto_para("xilófono cuántico"),
            "(sin resultados en la base documental)",
        )


class TestGeneradorSdA(unittest.TestCase):
    def setUp(self):
        self.buscador = BuscadorDocente(DOCUMENTOS_EJEMPLO)

    def test_sda_completa_y_con_fuentes(self):
        sda = generar_sda(self.buscador, "fotosíntesis", "3.º ESO", sesiones=4)
        for seccion in (
            "Situación de Aprendizaje",
            "Criterios de evaluación",
            "Secuencia de sesiones",
            "Evaluación",
            "DUA",
            "Fuentes utilizadas",
        ):
            self.assertIn(seccion, sda)
        self.assertIn("CE-EJ3", sda)

    def test_sda_avisa_de_revisar_normativa(self):
        sda = generar_sda(self.buscador, "ecosistemas", "1.º ESO")
        self.assertIn("normativa oficial", sda)


if __name__ == "__main__":
    unittest.main()
