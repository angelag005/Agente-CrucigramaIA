
import json
import re
import unicodedata

from pathlib import Path
from docx import Document


RUTA_RESULTADO = Path(
    "resultados/resultado_agente_3.json"
)

RUTA_WORD = Path(
    "documentos_generados/crucigrama.docx"
)


def cargar_resultado():
    """Carga el resultado generado por el Agente 3."""

    assert RUTA_RESULTADO.exists(), (
        "No existe el JSON del Agente 3."
    )

    with open(RUTA_RESULTADO, encoding="utf-8") as archivo:
        return json.load(archivo)


def normalizar(texto):
    """Normaliza palabras para compararlas con la cuadrícula."""

    texto = texto.upper()

    texto = unicodedata.normalize(
        "NFD",
        texto
    )

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return re.sub(r"[^A-Z0-9]", "", texto)


def test_dimensiones_cuadricula():
    """Comprueba las dimensiones de las matrices."""

    datos = cargar_resultado()

    filas = datos["filas"]
    columnas = datos["columnas"]

    vacia = datos["cuadricula_vacia"]
    resuelta = datos["cuadricula_resuelta"]
    numeracion = datos["numeracion"]

    assert len(vacia) == filas
    assert len(resuelta) == filas
    assert len(numeracion) == filas

    for matriz in (vacia, resuelta, numeracion):

        assert all(
            len(fila) == columnas
            for fila in matriz
        )


def test_palabras_correctamente_ubicadas():
    """Comprueba que las respuestas coincidan con la solución."""

    datos = cargar_resultado()

    cuadricula = datos["cuadricula_resuelta"]

    filas = datos["filas"]
    columnas = datos["columnas"]

    for palabra in datos["palabras"]:

        termino = normalizar(palabra["termino"])

        fila = palabra["fila"]
        columna = palabra["columna"]

        orientacion = palabra["orientacion"]

        assert termino, "Existe una palabra vacía."

        assert 0 <= fila < filas
        assert 0 <= columna < columnas

        if orientacion == "horizontal":

            assert columna + len(termino) <= columnas

            letras = "".join(
                cuadricula[fila][columna + i]
                for i in range(len(termino))
            )

        elif orientacion == "vertical":

            assert fila + len(termino) <= filas

            letras = "".join(
                cuadricula[fila + i][columna]
                for i in range(len(termino))
            )

        else:

            raise AssertionError(
                f"Orientación desconocida: {orientacion}"
            )

        assert normalizar(letras) == termino, (
            f"La palabra {palabra['termino']} "
            "no coincide con la cuadrícula."
        )

        assert (
            datos["numeracion"][fila][columna]
            == palabra["numero"]
        )


def test_correspondencia_pistas_respuestas():
    """Comprueba que cada respuesta tenga su pista numerada."""

    datos = cargar_resultado()

    pistas = {
        "horizontal": datos["pistas_horizontales"],
        "vertical": datos["pistas_verticales"]
    }

    numeros_por_orientacion = {
        "horizontal": set(),
        "vertical": set()
    }

    for palabra in datos["palabras"]:

        orientacion = palabra["orientacion"]
        numero = palabra["numero"]

        assert orientacion in numeros_por_orientacion

        numeros_por_orientacion[orientacion].add(numero)

    for orientacion, numeros in numeros_por_orientacion.items():

        numeros_pistas = set()

        for pista in pistas[orientacion]:

            coincidencia = re.match(
                r"^\s*(\d+)\.",
                pista
            )

            assert coincidencia, (
                f"La pista no tiene numeración: {pista}"
            )

            numeros_pistas.add(
                int(coincidencia.group(1))
            )

        assert numeros == numeros_pistas, (
            f"Las pistas {orientacion} "
            "no coinciden con las respuestas."
        )


def test_estructura_documento_word():
    """Comprueba la estructura básica del documento Word."""

    assert RUTA_WORD.exists(), (
        "No existe el documento Word generado."
    )

    documento = Document(RUTA_WORD)

    # Debe existir una tabla para representar la cuadrícula.
    assert len(documento.tables) >= 1

    # Debe existir el salto de página entre las dos secciones.
    saltos = documento.element.body.xpath(
        ".//w:br[@w:type='page']"
    )

    assert len(saltos) == 1, (
        "El documento debe tener un salto de página explícito."
    )

    # Comprobar que existen los títulos principales.
    textos = [
        parrafo.text.upper()
        for parrafo in documento.paragraphs
    ]

    texto_completo = " ".join(textos)

    assert "SOLUCIÓN DEL CRUCIGRAMA" in texto_completo

