
import json
from pathlib import Path

from agentes.contratos import ResultadoAgente3
from agentes.agente_4_word import generar_documento_word


if __name__ == "__main__":

    print("\n================================")
    print(" PRUEBA DEL AGENTE 4 - CRUCIGRAMIA")
    print("================================\n")

    try:

        # 1. Leer resultado del Agente 3.
        ruta_entrada = Path(
            "resultados/resultado_agente_3.json"
        )

        if not ruta_entrada.exists():
            raise FileNotFoundError(
                "No existe el resultado del Agente 3."
            )

        datos = json.loads(
            ruta_entrada.read_text(encoding="utf-8")
        )

        resultado_agente3 = ResultadoAgente3.model_validate(
            datos
        )

        print("Tema:", resultado_agente3.tema_principal)
        print("Filas:", resultado_agente3.filas)
        print("Columnas:", resultado_agente3.columnas)
        print("Palabras:", len(resultado_agente3.palabras))

        # 2. Generar documento Word.
        ruta = generar_documento_word(
            resultado_agente3
        )

        # 3. Comprobar que se creó.
        if not ruta.exists():
            raise FileNotFoundError(
                "No se encontró el documento generado."
            )

        print("\nDOCUMENTO GENERADO CORRECTAMENTE")
        print("Ubicación:", ruta.resolve())
        print("Tamaño:", ruta.stat().st_size, "bytes")

        print("\nAGENTE 4 FINALIZADO CORRECTAMENTE")

    except Exception as error:

        import traceback

        print("\nERROR EN EL AGENTE 4:")
        print("TIPO:", type(error).__name__)
        print("DETALLE:", repr(error))

        traceback.print_exc()
