
import json
import logging

from agentes.contratos import (
    ResultadoAgente1,
    ResultadoAgente2
)
from servicios.ia_local import generar_texto


logger = logging.getLogger("Agente2")


REGLAS_DIFICULTAD = {
    "basico": {
        "minimo": 8,
        "maximo": 12,
        "longitud": "entre 3 y 7 letras",
        "descripcion": "conceptos generales y definiciones directas"
    },
    "medio": {
        "minimo": 12,
        "maximo": 18,
        "longitud": "entre 5 y 10 letras",
        "descripcion": "conceptos específicos y definiciones por contexto"
    },
    "avanzado": {
        "minimo": 18,
        "maximo": 25,
        "longitud": "entre 7 y 15 letras",
        "descripcion": "conceptos técnicos y definiciones indirectas"
    }
}


def construir_conceptos(
    resultado_agente1: ResultadoAgente1,
    cantidad: int,
    nivel: str
) -> ResultadoAgente2:

    logger.info("Agente 2 iniciado.")

    # 1. Validar el nivel de dificultad.
    nivel = nivel.lower().strip()

    if nivel not in REGLAS_DIFICULTAD:
        raise ValueError(
            "El nivel debe ser basico, medio o avanzado."
        )

    reglas = REGLAS_DIFICULTAD[nivel]

    # 2. Validar la cantidad de palabras.
    if not isinstance(cantidad, int) or isinstance(cantidad, bool):
        raise ValueError("La cantidad debe ser un número entero.")

    if not reglas["minimo"] <= cantidad <= reglas["maximo"]:
        raise ValueError(
            f"Para nivel {nivel}, la cantidad debe estar "
            f"entre {reglas['minimo']} y {reglas['maximo']}."
        )

    # 3. Preparar los conceptos del Agente 1.
    conceptos_disponibles = resultado_agente1.conceptos

    if len(conceptos_disponibles) < cantidad:
        raise ValueError(
            "El Agente 1 no encontró suficientes conceptos. "
            f"Disponibles: {len(conceptos_disponibles)}. "
            f"Solicitados: {cantidad}."
        )

    conceptos_texto = "\n".join(
        f"- {concepto}"
        for concepto in conceptos_disponibles
    )

    # 4. Construir el prompt.
    prompt = f"""
Eres un especialista en diseño de crucigramas educativos.

Tu tarea es seleccionar términos y crear definiciones
basándote exclusivamente en los conceptos proporcionados.

TEMA:
{resultado_agente1.tema_principal}

RESUMEN DE LAS FUENTES:
{resultado_agente1.resumen}

CONCEPTOS DISPONIBLES:
{conceptos_texto}

PARÁMETROS:
Nivel: {nivel}
Cantidad exacta: {cantidad}
Longitud de las palabras: {reglas['longitud']}
Características: {reglas['descripcion']}

INSTRUCCIONES:
1. Selecciona exactamente {cantidad} términos.
2. No repitas términos.
3. Selecciona conceptos pertinentes para un crucigrama.
4. Respeta la longitud indicada cuando sea posible.
5. Redacta definiciones claras y correctas.
6. Las definiciones deben corresponder al nivel seleccionado.
7. No incluyas la respuesta dentro de su propia definición.
8. No inventes información que no aparezca en las fuentes.
9. Utiliza español.
10. Clasifica todos los términos con el nivel solicitado.

RESPONDE ÚNICAMENTE CON JSON VÁLIDO:

{{
    "tema_principal": "Tema del crucigrama",
    "nivel_dificultad": "{nivel}",
    "conceptos": [
        {{
            "termino": "PALABRA",
            "definicion": "Descripción del concepto",
            "dificultad": "{nivel}"
        }}
    ]
}}
"""

    # 5. Solicitar respuesta a Qwen.
    logger.info("Solicitando selección de conceptos a Qwen.")

    respuesta = generar_texto(prompt)

    
    # 6. Validar la respuesta JSON.
    try:
        inicio = respuesta.find("{")

        if inicio == -1:
            raise ValueError("No se encontró JSON en la respuesta.")

        datos, _ = json.JSONDecoder().raw_decode(
            respuesta[inicio:]
        )

        # Comprobar que la IA haya entregado una lista.
        if not isinstance(datos.get("conceptos"), list):
            raise ValueError(
                "La IA no entregó una lista de conceptos."
            )

        # Si entrega más conceptos de los solicitados,
        # conservar únicamente la cantidad requerida.
        if len(datos["conceptos"]) > cantidad:
            logger.warning(
                "Qwen entregó %s conceptos. Se conservarán %s.",
                len(datos["conceptos"]),
                cantidad
            )

            datos["conceptos"] = datos["conceptos"][:cantidad]

        # Validar la estructura mediante Pydantic.
        resultado = ResultadoAgente2.model_validate(datos)

    except Exception as error:
        raise RuntimeError(
            f"Respuesta inválida del Agente 2: {error}"
        )

    # 7. Comprobar cantidad y nivel.
    if len(resultado.conceptos) != cantidad:
        raise ValueError(
            f"Se solicitaron {cantidad} conceptos, "
            f"pero la IA entregó {len(resultado.conceptos)}."
        )

    if resultado.nivel_dificultad != nivel:
        raise ValueError(
            "El nivel de dificultad de la respuesta no coincide."
        )

    # 8. Comprobar duplicados.
    terminos = [
        concepto.termino.casefold().strip()
        for concepto in resultado.conceptos
    ]

    if len(terminos) != len(set(terminos)):
        raise ValueError("El Agente 2 generó términos repetidos.")

    for concepto in resultado.conceptos:
        if concepto.dificultad != nivel:
            raise ValueError(
                f"Nivel incorrecto para: {concepto.termino}"
            )

    logger.info(
        "Agente 2 finalizado correctamente. "
        "Conceptos seleccionados: %s",
        len(resultado.conceptos)
    )

    return resultado
