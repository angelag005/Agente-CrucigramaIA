
from pathlib import Path
from faster_whisper import WhisperModel


def transcribir_audio(ruta_archivo: str) -> str:
    """
    Transcribe un archivo de audio al español
    utilizando Faster-Whisper localmente.
    """

    ruta = Path(ruta_archivo)

    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el audio: {ruta}"
        )

    if ruta.suffix.lower() != ".mp3":
        raise ValueError("El archivo debe tener formato MP3.")

    try:
        modelo = WhisperModel(
            "tiny",
            device="cpu",
            compute_type="int8"
        )

        segmentos, informacion = modelo.transcribe(
            str(ruta),
            language="es",
            beam_size=1,
            vad_filter=True
        )

        partes = []

        for segmento in segmentos:
            texto = segmento.text.strip()

            if texto:
                partes.append(texto)

        transcripcion = " ".join(partes).strip()

        if not transcripcion:
            raise ValueError(
                "No se pudo obtener texto del audio."
            )

        return transcripcion

    except (FileNotFoundError, ValueError):
        raise
    except Exception as error:
        raise RuntimeError(
            f"No fue posible transcribir el audio: {error}"
        )
