
import os
import requests

from dotenv import load_dotenv

# Cargar variables de entorno.
load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/generate"
)

MODELO_IA = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:1.5b"
)


def generar_texto(prompt):
    """
    Envía una instrucción al modelo de inteligencia artificial
    y devuelve la respuesta generada.
    """

    datos = {
        "model": MODELO_IA,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    try:
        respuesta = requests.post(
            OLLAMA_URL,
            json=datos,
            timeout=600
        )

        respuesta.raise_for_status()

        resultado = respuesta.json()

        return resultado["response"].strip()

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "No se pudo conectar con Ollama. "
            "Verifica que Ollama esté ejecutándose."
        )

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "La inteligencia artificial tardó demasiado en responder."
        )

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Error al comunicarse con Ollama: {error}"
        )

    except (ValueError, KeyError):
        raise RuntimeError(
            "Ollama devolvió una respuesta que no se pudo interpretar."
        )
