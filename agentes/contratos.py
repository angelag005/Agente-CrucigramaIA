
from typing import Literal

from pydantic import BaseModel, Field


# ==========================================
# CONTRATO DEL AGENTE 1
# ==========================================

class ResultadoAgente1(BaseModel):
    tema_principal: str = Field(
        min_length=3,
        description="Tema principal de las fuentes."
    )

    resumen: str = Field(
        min_length=10,
        description="Resumen del contenido del PDF y MP3."
    )

    conceptos: list[str] = Field(
        min_length=1,
        description="Conceptos relevantes encontrados."
    )


# ==========================================
# CONTRATO DEL AGENTE 2
# ==========================================

class ConceptoCrucigrama(BaseModel):
    termino: str = Field(min_length=3)
    definicion: str = Field(min_length=10)

    dificultad: Literal[
        "basico",
        "medio",
        "avanzado"
    ]


class ResultadoAgente2(BaseModel):
    tema_principal: str

    nivel_dificultad: Literal[
        "basico",
        "medio",
        "avanzado"
    ]

    conceptos: list[ConceptoCrucigrama] = Field(
        min_length=1
    )


# ==========================================
# CONTRATO DEL AGENTE 3
# ==========================================

class PalabraUbicada(BaseModel):
    termino: str
    definicion: str

    numero: int = Field(ge=1)

    fila: int = Field(ge=0)
    columna: int = Field(ge=0)

    orientacion: Literal[
        "horizontal",
        "vertical"
    ]



class ResultadoAgente3(BaseModel):

    tema_principal: str

    filas: int = Field(gt=0)
    columnas: int = Field(gt=0)

    cuadricula_vacia: list[list[str]]

    cuadricula_resuelta: list[list[str]]

    numeracion: list[list[int]]

    palabras: list[PalabraUbicada] = Field(
        min_length=1
    )

    pistas_horizontales: list[str]

    pistas_verticales: list[str]
