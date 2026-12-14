
from pydantic import BaseModel, Field


class ResultadoAgente1(BaseModel):
    """
    Contrato de salida del Agente 1.
    """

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


from typing import Literal
from pydantic import BaseModel, Field


class ConceptoCrucigrama(BaseModel):
    termino: str = Field(min_length=3)
    definicion: str = Field(min_length=10)
    dificultad: Literal["basico", "medio", "avanzado"]


class ResultadoAgente2(BaseModel):
    tema_principal: str
    nivel_dificultad: Literal["basico", "medio", "avanzado"]
    conceptos: list[ConceptoCrucigrama] = Field(min_length=1)
