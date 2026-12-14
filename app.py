
import argparse
import logging

from pathlib import Path
from agentes.agente_coordinador import ejecutar_sistema


def crear_argumentos():
    """Define los parámetros de ejecución del sistema."""

    parser = argparse.ArgumentParser(
        description=(
            "CrucigramIA: generación automática "
            "de crucigramas educativos."
        )
    )

    parser.add_argument(
        "--pdf",
        required=True,
        help="Ruta del documento PDF."
    )

    parser.add_argument(
        "--mp3",
        required=True,
        help="Ruta del archivo de audio MP3."
    )

    parser.add_argument(
        "--cantidad",
        type=int,
        default=8,
        help="Cantidad de palabras del crucigrama."
    )

    parser.add_argument(
        "--nivel",
        choices=["basico", "medio", "avanzado"],
        default="basico",
        help="Nivel de dificultad."
    )

    return parser.parse_args()


def main():
    """Ejecuta el sistema completo CrucigramIA."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    argumentos = crear_argumentos()

    try:

        print("\n================================")
        print("       CRUCIGRAMIA")
        print("================================")

        print(f"PDF: {argumentos.pdf}")
        print(f"MP3: {argumentos.mp3}")
        print(f"Cantidad: {argumentos.cantidad}")
        print(f"Nivel: {argumentos.nivel}")

        resultado = ejecutar_sistema(
            ruta_pdf=argumentos.pdf,
            ruta_mp3=argumentos.mp3,
            cantidad=argumentos.cantidad,
            nivel=argumentos.nivel
        )

        print("\nSISTEMA EJECUTADO CORRECTAMENTE")

        print("\nREPORTE FINAL:")

        for clave, valor in resultado.items():
            print(f"{clave}: {valor}")

        print("\nProceso finalizado.")

    except (ValueError, FileNotFoundError, RuntimeError) as error:

        print("\nERROR EN CRUCIGRAMIA:")
        print(error)

    except Exception:

        logging.exception(
            "Error inesperado durante la ejecución."
        )


if __name__ == "__main__":
    main()
