
import logging
import shutil
import uuid

from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    HTTPException
)

from fastapi.responses import FileResponse

from agentes.agente_coordinador import ejecutar_sistema


# Configuración
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("API_CrucigramIA")

app = FastAPI(
    title="CrucigramIA",
    description="Sistema multiagente para generar crucigramas educativos.",
    version="1.0.0"
)

CARPETA_ARCHIVOS = Path("archivos")
CARPETA_DOCUMENTOS = Path("documentos_generados")

CARPETA_ARCHIVOS.mkdir(exist_ok=True)
CARPETA_DOCUMENTOS.mkdir(exist_ok=True)


@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a CrucigramIA",
        "estado": "activo"
    }


@app.post("/generar")
async def generar(
    pdf: UploadFile = File(...),
    mp3: UploadFile = File(...),
    cantidad: int = Form(8),
    nivel: str = Form("basico")
):

    identificador = uuid.uuid4().hex

    ruta_pdf = CARPETA_ARCHIVOS / f"{identificador}.pdf"
    ruta_mp3 = CARPETA_ARCHIVOS / f"{identificador}.mp3"

    try:

        if not pdf.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="El archivo debe ser PDF."
            )

        if not mp3.filename.lower().endswith(".mp3"):
            raise HTTPException(
                status_code=400,
                detail="El archivo debe ser MP3."
            )

        if nivel not in ["basico", "medio", "avanzado"]:
            raise HTTPException(
                status_code=400,
                detail="Nivel de dificultad inválido."
            )

        if cantidad < 2 or cantidad > 25:
            raise HTTPException(
                status_code=400,
                detail="La cantidad debe estar entre 2 y 25."
            )

        with ruta_pdf.open("wb") as archivo:
            shutil.copyfileobj(pdf.file, archivo)

        with ruta_mp3.open("wb") as archivo:
            shutil.copyfileobj(mp3.file, archivo)

        resultado = ejecutar_sistema(
            ruta_pdf=str(ruta_pdf),
            ruta_mp3=str(ruta_mp3),
            cantidad=cantidad,
            nivel=nivel
        )

        ruta_word = Path(resultado["documento"])

        return FileResponse(
            path=ruta_word,
            filename="crucigrama.docx",
            media_type=(
                "application/vnd.openxmlformats-officedocument."
                "wordprocessingml.document"
            )
        )

    except HTTPException:
        raise

    except Exception as error:

        logger.exception("Error generando crucigrama.")

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:

        if ruta_pdf.exists():
            ruta_pdf.unlink()

        if ruta_mp3.exists():
            ruta_mp3.unlink()


@app.get("/salud")
def comprobar_salud():

    return {
        "estado": "correcto",
        "sistema": "CrucigramIA"
    }
