
import re
import unicodedata
import logging

from agentes.contratos import (
    ResultadoAgente2,
    ResultadoAgente3,
    PalabraUbicada
)


logger = logging.getLogger("Agente3")


def normalizar_termino(termino: str) -> str:
    """Elimina espacios, tildes y caracteres especiales."""

    texto = unicodedata.normalize("NFD", termino)

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return re.sub(r"[^A-Z]", "", texto.upper())


def obtener_candidatos(palabra, colocadas, cuadricula):
    """Busca posiciones donde una palabra pueda cruzarse."""

    candidatos = set()

    for orientacion_existente, fila_existente, columna_existente, palabra_existente in colocadas:

        for i, letra in enumerate(palabra_existente):

            for j, otra_letra in enumerate(palabra):

                if letra != otra_letra:
                    continue

                if orientacion_existente == "horizontal":
                    fila = fila_existente - j
                    columna = columna_existente + i
                    orientacion = "vertical"
                else:
                    fila = fila_existente + i
                    columna = columna_existente - j
                    orientacion = "horizontal"

                candidatos.add(
                    (fila, columna, orientacion)
                )

    return sorted(candidatos)


def posicion_valida(palabra, fila, columna, orientacion, cuadricula):

    if orientacion == "horizontal":

        anterior = (fila, columna - 1)
        siguiente = (fila, columna + len(palabra))

    else:

        anterior = (fila - 1, columna)
        siguiente = (fila + len(palabra), columna)

    # Evitar que existan letras pegadas en los extremos.
    if anterior in cuadricula or siguiente in cuadricula:
        return False

    cruces = 0

    for i, letra in enumerate(palabra):

        if orientacion == "horizontal":
            posicion = (fila, columna + i)
            vecinos = [
                (fila - 1, columna + i),
                (fila + 1, columna + i)
            ]
        else:
            posicion = (fila + i, columna)
            vecinos = [
                (fila, columna + i - 1),
                (fila, columna + i + 1)
            ]

        existente = cuadricula.get(posicion)

        if existente is not None:

            if existente != letra:
                return False

            cruces += 1

        else:

            # Evitar letras adyacentes que no formen cruces.
            for vecino in vecinos:

                if vecino in cuadricula:
                    return False

    return cruces > 0


def colocar_palabras(conceptos):

    palabras = [
        normalizar_termino(c.termino)
        for c in conceptos
    ]

    if any(not palabra for palabra in palabras):
        raise ValueError("Hay términos que no contienen letras válidas.")

    if len(palabras) != len(set(palabras)):
        raise ValueError("Existen palabras duplicadas.")

    cuadricula = {}
    colocadas = []

    # Empezar con la palabra más larga.
    indice_inicial = max(
        range(len(palabras)),
        key=lambda i: len(palabras[i])
    )

    primera = palabras[indice_inicial]

    for i, letra in enumerate(primera):
        cuadricula[(0, i)] = letra

    colocadas.append(
        ("horizontal", 0, 0, primera)
    )

    restantes = [
        i for i in range(len(palabras))
        if i != indice_inicial
    ]

    def buscar(restantes):

        if not restantes:
            return True

        # Buscar primero palabras que tengan posiciones posibles.
        opciones = []

        for indice in restantes:

            candidatos = obtener_candidatos(
                palabras[indice],
                colocadas,
                cuadricula
            )

            validos = []

            for fila, columna, orientacion in candidatos:

                if posicion_valida(
                    palabras[indice],
                    fila,
                    columna,
                    orientacion,
                    cuadricula
                ):
                    validos.append(
                        (fila, columna, orientacion)
                    )

            if validos:
                opciones.append(
                    (indice, validos)
                )

        if not opciones:
            return False

        # Priorizar la palabra con más alternativas.
        opciones.sort(
            key=lambda elemento: len(elemento[1]),
            reverse=True
        )

        for indice, candidatos in opciones:

            palabra = palabras[indice]

            for fila, columna, orientacion in candidatos:

                posiciones_nuevas = []

                for i, letra in enumerate(palabra):

                    if orientacion == "horizontal":
                        posicion = (fila, columna + i)
                    else:
                        posicion = (fila + i, columna)

                    if posicion not in cuadricula:
                        cuadricula[posicion] = letra
                        posiciones_nuevas.append(posicion)

                colocadas.append(
                    (orientacion, fila, columna, palabra)
                )

                nuevos_restantes = [
                    x for x in restantes if x != indice
                ]

                if buscar(nuevos_restantes):
                    return True

                # Deshacer la colocación si no funciona.
                colocadas.pop()

                for posicion in posiciones_nuevas:
                    del cuadricula[posicion]

        return False

    if not buscar(restantes):
        raise ValueError(
            "No fue posible cruzar todas las palabras. "
            "Se necesitan otros términos compatibles."
        )

    return cuadricula, colocadas


def generar_crucigrama(resultado_agente2: ResultadoAgente2):

    logger.info("Iniciando Agente 3.")

    conceptos = resultado_agente2.conceptos

    if len(conceptos) < 2:
        raise ValueError(
            "Se necesitan al menos dos conceptos."
        )

    # 1. Construir la cuadrícula.
    cuadricula, colocadas = colocar_palabras(conceptos)

    # 2. Calcular dimensiones.
    min_fila = min(f for f, c in cuadricula)
    max_fila = max(f for f, c in cuadricula)

    min_columna = min(c for f, c in cuadricula)
    max_columna = max(c for f, c in cuadricula)

    filas = max_fila - min_fila + 1
    columnas = max_columna - min_columna + 1
    
    # 3. Crear matrices.
    vacia = [
        ["■" for _ in range(columnas)]
        for _ in range(filas)
    ]

    resuelta = [
        ["■" for _ in range(columnas)]
        for _ in range(filas)
    ]

    numeracion = [
        [0 for _ in range(columnas)]
        for _ in range(filas)
    ]

    for (fila, columna), letra in cuadricula.items():

        f = fila - min_fila
        c = columna - min_columna

        vacia[f][c] = "□"
        resuelta[f][c] = letra


    # 4. Calcular posiciones iniciales y numeración.
    inicios = []

    for orientacion, fila, columna, palabra in colocadas:

        inicios.append(
            (fila - min_fila, columna - min_columna,
             orientacion, palabra)
        )

    posiciones = sorted(
        set((f, c) for f, c, _, _ in inicios)
    )

    numeros = {
        posicion: numero
        for numero, posicion in enumerate(posiciones, start=1)
    }

    # Registrar la numeración en la cuadrícula.
    for (fila, columna), numero in numeros.items(): numeracion[fila][columna] = numero

    # 5. Construir palabras y pistas.
    palabras_ubicadas = []
    horizontales = []
    verticales = []

    for fila, columna, orientacion, palabra in inicios:

        numero = numeros[(fila, columna)]

        concepto = next(
            c for c in conceptos
            if normalizar_termino(c.termino) == palabra
        )

        palabras_ubicadas.append(
            PalabraUbicada(
                termino=concepto.termino,
                definicion=concepto.definicion,
                numero=numero,
                fila=fila,
                columna=columna,
                orientacion=orientacion
            )
        )

        pista = f"{numero}. {concepto.definicion}"

        if orientacion == "horizontal":
            horizontales.append(pista)
        else:
            verticales.append(pista)

    # 6. Ordenar resultados.
    palabras_ubicadas.sort(
        key=lambda p: p.numero
    )

    logger.info(
        "Crucigrama generado: %s palabras, %s filas y %s columnas.",
        len(palabras_ubicadas),
        filas,
        columnas
    )

    return ResultadoAgente3(
        tema_principal=resultado_agente2.tema_principal,
        filas=filas,
        columnas=columnas,
        cuadricula_vacia=vacia,
        cuadricula_resuelta=resuelta,
        palabras=palabras_ubicadas,
        pistas_horizontales=horizontales,
        pistas_verticales=verticales,
        numeracion=numeracion
    )
