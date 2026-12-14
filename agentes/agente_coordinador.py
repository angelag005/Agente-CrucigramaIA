
import json
import logging

from pathlib import Path

from agentes.agente_1_analizador import analizar_fuentes
from agentes.agente_2_conceptos import construir_conceptos
from agentes.agente_3_crucigramas import generar_crucigrama
from agentes.agente_4_word import generar_documento_word

from agentes.contratos import (
    ResultadoAgente1,
    ResultadoAgente2,
    ResultadoAgente3
)


# Configurar registros de ejecución.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("Coordinador")


def guardar_json(resultado, nombre):

    carpeta = Path("resultados")
    carpeta.mkdir(parents=True, exist_ok=True)

    ruta = carpeta / nombre

    ruta.write_text(
        resultado.model_dump_json(indent=4),
        encoding="utf-8"
    )

    logger.info("Resultado guardado: %s", ruta)

    return ruta


def ejecutar_sistema(
    ruta_pdf,
    ruta_mp3,
    cantidad=8,
    nivel="basico"
):

    logger.info("INICIANDO SISTEMA CRUCIGRAMIA")

    # Validar parámetros.
    if cantidad < 2:
        raise ValueError(
            "La cantidad mínima de palabras es 2."
        )

    if nivel not in ["basico", "medio", "avanzado"]:
        raise ValueError("Nivel de dificultad inválido.")

    pdf = Path(ruta_pdf)
    mp3 = Path(ruta_mp3)

    if not pdf.is_file():
        raise FileNotFoundError(
            f"No se encontró el PDF: {pdf}"
        )

    if not mp3.is_file():
        raise FileNotFoundError(
            f"No se encontró el MP3: {mp3}"
        )

    try:

        # =================================
        # AGENTE 1
        # =================================

        logger.info("EJECUTANDO AGENTE 1")

        resultado1 = analizar_fuentes(
            str(pdf),
            str(mp3)
        )

        resultado1 = ResultadoAgente1.model_validate(
            resultado1.model_dump()
        )

        guardar_json(
            resultado1,
            "resultado_agente_1.json"
        )

        logger.info("AGENTE 1 FINALIZADO")

        # =================================
        # AGENTE 2
        # =================================

        logger.info("EJECUTANDO AGENTE 2")

        resultado2 = construir_conceptos(
            resultado1,
            cantidad=cantidad,
            nivel=nivel
        )

        resultado2 = ResultadoAgente2.model_validate(
            resultado2.model_dump()
        )

        if len(resultado2.conceptos) != cantidad:
            raise ValueError(
                "El Agente 2 no entregó la cantidad solicitada."
            )

        guardar_json(
            resultado2,
            "resultado_agente_2.json"
        )

        logger.info("AGENTE 2 FINALIZADO")

        # =================================
        # AGENTE 3
        # =================================

        logger.info("EJECUTANDO AGENTE 3")

        resultado3 = generar_crucigrama(
            resultado2
        )

        resultado3 = ResultadoAgente3.model_validate(
            resultado3.model_dump()
        )

        if len(resultado3.palabras) != cantidad:
            raise ValueError(
                "El Agente 3 no colocó todas las palabras."
            )

        guardar_json(
            resultado3,
            "resultado_agente_3.json"
        )

        logger.info("AGENTE 3 FINALIZADO")

        # =================================
        # AGENTE 4
        # =================================

        logger.info("EJECUTANDO AGENTE 4")

        ruta_word = generar_documento_word(
            resultado3
        )

        if not Path(ruta_word).is_file():
            raise FileNotFoundError(
                "El documento Word no fue generado."
            )

        logger.info("AGENTE 4 FINALIZADO")

        # =================================
        # RESULTADO FINAL
        # =================================

        reporte = {
            "estado": "completado",
            "tema": resultado1.tema_principal,
            "cantidad_solicitada": cantidad,
            "cantidad_generada": len(resultado3.palabras),
            "nivel": nivel,
            "documento": str(ruta_word)
        }

        ruta_reporte = Path("resultados/reporte_ejecucion.json")

        ruta_reporte.write_text(
            json.dumps(
                reporte,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        logger.info("SISTEMA CRUCIGRAMIA FINALIZADO")

        return reporte

    except Exception:

        logger.exception(
            "ERROR DURANTE LA EJECUCIÓN DEL SISTEMA"
        )

        raise
