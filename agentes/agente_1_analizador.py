
import json
import logging
import re

from agentes.contratos import ResultadoAgente1
from servicios.pdf import extraer_texto_pdf
from servicios.audio import transcribir_audio
from servicios.ia_local import generar_texto


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("Agente1")


def limpiar_texto(texto: str) -> str:
    """
    Elimina líneas vacías y repeticiones exactas.
    """

    lineas = texto.splitlines()
    resultado = []
    anteriores = set()

    for linea in lineas:
        linea = re.sub(r"\s+", " ", linea).strip()

        if not linea:
            continue

        if linea in anteriores:
            continue

        anteriores.add(linea)
        resultado.append(linea)

    return "\n".join(resultado)


def analizar_fuentes(
    ruta_pdf: str,
    ruta_mp3: str
) -> ResultadoAgente1:

    logger.info("Agente 1 iniciado.")

    # 1. Extraer información del PDF.
    logger.info("Extrayendo texto del PDF.")

    texto_pdf = extraer_texto_pdf(ruta_pdf)

    # 2. Transcribir el podcast.
    logger.info("Transcribiendo audio MP3.")

    texto_audio = transcribir_audio(ruta_mp3)

    # 3. Consolidar las dos fuentes.
    logger.info("Consolidando información.")

    contenido = (
        "CONTENIDO DEL DOCUMENTO PDF:\n"
        + texto_pdf
        + "\n\nCONTENIDO DEL PODCAST MP3:\n"
        + texto_audio
    )

    contenido = limpiar_texto(contenido)

    # Evitar enviar una cantidad excesiva de texto al modelo.
    contenido = contenido[:10000]

    # 4. Preparar la instrucción para la IA.
    prompt = f"""
Eres un analista de contenido educativo.

Analiza exclusivamente la información de las siguientes fuentes.

TAREAS:
1. Identifica la temática principal.
2. Escribe un resumen claro y coherente.
3. Extrae entre 12 y 20 conceptos relevantes.
4. Evita conceptos repetidos.
5. No inventes información que no esté en las fuentes.
6. Incluye conceptos que aparezcan en el PDF o en el podcast.
7. Utiliza español.

RESPONDE ÚNICAMENTE CON UN OBJETO JSON
con esta estructura exacta:

{{
    "tema_principal": "Tema identificado",
    "resumen": "Resumen del contenido",
    "conceptos": [
        "concepto uno",
        "concepto dos",
        "concepto tres"
    ]
}}

FUENTES:

{contenido}
"""

    # 5. Solicitar el análisis a Qwen.
    logger.info("Solicitando análisis a Qwen.")

    respuesta = generar_texto(prompt)

    # 6. Convertir la respuesta a JSON.
    try:
        inicio = respuesta.find("{")

        if inicio == -1:
            raise ValueError("No se encontró un objeto JSON.")

        datos, _ = json.JSONDecoder().raw_decode(
            respuesta[inicio:]
        )

        resultado = ResultadoAgente1.model_validate(datos)

    except Exception as error:
        logger.error("Error validando la respuesta de IA.")

        raise RuntimeError(
            f"El Agente 1 recibió una respuesta inválida: {error}"
        )

    logger.info(
        "Agente 1 finalizado correctamente. "
        "Conceptos encontrados: %s",
        len(resultado.conceptos)
    )

    return resultado
