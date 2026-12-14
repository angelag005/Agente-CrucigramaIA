
from pathlib import Path
from pypdf import PdfReader


def extraer_texto_pdf(ruta_archivo: str) -> str:
    """
    Extrae el texto de todas las páginas de un PDF.
    """

    ruta = Path(ruta_archivo)

    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el PDF: {ruta}"
        )

    if ruta.suffix.lower() != ".pdf":
        raise ValueError("El archivo debe tener formato PDF.")

    try:
        lector = PdfReader(str(ruta))

        if lector.is_encrypted:
            raise ValueError("El PDF está protegido con contraseña.")

        paginas = []

        for numero, pagina in enumerate(lector.pages, start=1):
            texto = pagina.extract_text() or ""

            if texto.strip():
                paginas.append(
                    f"Página {numero}:\n{texto}"
                )

        resultado = "\n\n".join(paginas).strip()

        if not resultado:
            raise ValueError(
                "El PDF no contiene texto extraíble. "
                "Puede ser un documento escaneado que requiere OCR."
            )

        return resultado

    except FileNotFoundError:
        raise
    except ValueError:
        raise
    except Exception as error:
        raise RuntimeError(
            f"No fue posible leer el PDF: {error}"
        )
