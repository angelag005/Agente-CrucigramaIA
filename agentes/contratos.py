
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
