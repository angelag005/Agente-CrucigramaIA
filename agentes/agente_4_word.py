import logging
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import (
    WD_TABLE_ALIGNMENT,
    WD_CELL_VERTICAL_ALIGNMENT
)
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from agentes.contratos import ResultadoAgente3


logger = logging.getLogger("Agente4")


def aplicar_sombreado(celda, color):
    """Aplica un color de fondo a una celda."""

    propiedades = celda._tc.get_or_add_tcPr()

    sombreado = OxmlElement("w:shd")
    sombreado.set(qn("w:fill"), color)

    propiedades.append(sombreado)


def configurar_bordes(celda):
    """Configura los bordes de las casillas."""

    propiedades = celda._tc.get_or_add_tcPr()

    bordes = OxmlElement("w:tcBorders")

    for lado in ("top", "left", "bottom", "right"):

        borde = OxmlElement(f"w:{lado}")
        borde.set(qn("w:val"), "single")
        borde.set(qn("w:sz"), "4")
        borde.set(qn("w:color"), "777777")

        bordes.append(borde)

    propiedades.append(bordes)


def escribir_cuadricula(
    documento,
    matriz,
    numeracion=None
):
    """Dibuja una cuadrícula de crucigrama en Word."""

    filas = len(matriz)
    columnas = len(matriz[0])

    if filas == 0 or columnas == 0:
        raise ValueError("La cuadrícula está vacía.")

    if any(len(fila) != columnas for fila in matriz):
        raise ValueError("La cuadrícula tiene dimensiones irregulares.")

    if numeracion is not None:
        if len(numeracion) != filas:
            raise ValueError("La numeración no coincide con las filas.")

        if any(len(fila) != columnas for fila in numeracion):
            raise ValueError("La numeración no coincide con las columnas.")

    tabla = documento.add_table(
        rows=filas,
        cols=columnas
    )

    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
    tabla.autofit = False

    # Ajustar el tamaño para que la cuadrícula quepa en la página.
    tamano = min(0.28, 5.5 / max(filas, columnas))
    tamano = max(0.12, tamano)

    for i in range(filas):

        for j in range(columnas):

            celda = tabla.cell(i, j)

            celda.width = Inches(tamano)
            celda.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

            configurar_bordes(celda)

            parrafo = celda.paragraphs[0]
            parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER

            parrafo.paragraph_format.space_before = Pt(0)
            parrafo.paragraph_format.space_after = Pt(0)

            valor = matriz[i][j]

            if valor == "■":

                aplicar_sombreado(celda, "202020")
                continue

            aplicar_sombreado(celda, "FFFFFF")

            numero = 0

            if numeracion is not None:
                numero = numeracion[i][j]

            if numero > 0:

                run_numero = parrafo.add_run(str(numero))
                run_numero.font.size = Pt(5)
                run_numero.font.bold = True
                run_numero.font.superscript = True

            if valor == "□":
                letra = " "
            else:
                letra = valor

            run_letra = parrafo.add_run(letra)
            run_letra.font.size = Pt(max(6, tamano * 25))
            run_letra.font.bold = True

    return tabla


def agregar_pistas(celda, titulo, pistas):

    parrafo = celda.add_paragraph()
    parrafo.paragraph_format.space_after = Pt(4)

    run = parrafo.add_run(titulo)
    run.bold = True
    run.font.size = Pt(11)

    for pista in pistas:

        parrafo = celda.add_paragraph()

        parrafo.paragraph_format.space_before = Pt(1)
        parrafo.paragraph_format.space_after = Pt(3)

        run = parrafo.add_run(pista)
        run.font.size = Pt(8)


def generar_documento_word(
    resultado: ResultadoAgente3,
    ruta_salida="documentos_generados/crucigrama.docx"
):
    """Genera el documento Word de dos páginas."""

    logger.info("Iniciando Agente 4.")

    # Validar dimensiones.
    if resultado.filas != len(resultado.cuadricula_vacia):
        raise ValueError("Las filas de la cuadrícula no coinciden.")

    if resultado.columnas != len(resultado.cuadricula_vacia[0]):
        raise ValueError("Las columnas de la cuadrícula no coinciden.")

    if len(resultado.cuadricula_resuelta) != resultado.filas:
        raise ValueError("La solución tiene filas incorrectas.")

    if len(resultado.numeracion) != resultado.filas:
        raise ValueError("La numeración tiene filas incorrectas.")

    # Crear documento.
    documento = Document()

    seccion = documento.sections[0]

    seccion.orientation = WD_ORIENT.LANDSCAPE
    seccion.page_width = Cm(29.7)
    seccion.page_height = Cm(21)

    seccion.top_margin = Inches(0.4)
    seccion.bottom_margin = Inches(0.4)
    seccion.left_margin = Inches(0.4)
    seccion.right_margin = Inches(0.4)

    # =====================================
    # PÁGINA 1: CRUCIGRAMA SIN SOLUCIONES
    # =====================================

    titulo = documento.add_heading(
        resultado.tema_principal,
        level=1
    )

    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitulo = documento.add_paragraph(
        "CRUCIGRAMA EDUCATIVO"
    )

    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitulo.runs[0].bold = True
    subtitulo.runs[0].font.size = Pt(12)

    # Tabla exterior para organizar cuadrícula y pistas.
    distribucion = documento.add_table(
        rows=1,
        cols=2
    )

    distribucion.autofit = False
    distribucion.alignment = WD_TABLE_ALIGNMENT.CENTER

    celda_grid = distribucion.cell(0, 0)
    celda_pistas = distribucion.cell(0, 1)

    celda_grid.width = Inches(6)
    celda_pistas.width = Inches(4)

    parrafo = celda_grid.paragraphs[0]
    parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER

   
    # Cuadrícula vacía en la primera página.
    escribir_cuadricula(
        documento,
        resultado.cuadricula_vacia,
        resultado.numeracion
    )

    # Pistas horizontales.
    agregar_pistas(
        documento,
        "PISTAS HORIZONTALES",
        resultado.pistas_horizontales
    )

    # Pistas verticales.
    agregar_pistas(
        documento,
        "PISTAS VERTICALES",
        resultado.pistas_verticales
    )


    # =====================================
    # PÁGINA 2: CRUCIGRAMA RESUELTO
    # =====================================

    documento.add_page_break()

    titulo = documento.add_heading(
        "SOLUCIÓN DEL CRUCIGRAMA",
        level=1
    )

    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitulo = documento.add_paragraph(
        resultado.tema_principal
    )

    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    escribir_cuadricula(
        documento,
        resultado.cuadricula_resuelta,
        resultado.numeracion
    )

    # Guardar documento.
    ruta = Path(ruta_salida)

    ruta.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    documento.save(ruta)

    logger.info("Documento Word generado: %s", ruta)

    return ruta
