"""Asistente Docente IA · demo con documentos de ejemplo inventados."""

from .datos_ejemplo import DOCUMENTOS_EJEMPLO
from .generador import generar_sda
from .retriever import BuscadorDocente

__all__ = ["DOCUMENTOS_EJEMPLO", "BuscadorDocente", "generar_sda"]
