
import json
from pathlib import Path

from agentes.agente_1_analizador import analizar_fuentes


if __name__ == "__main__":

    print("\n================================")
    print(" PRUEBA DEL AGENTE 1 - CRUCIGRAMIA")
    print("================================\n")

    try:
        resultado = analizar_fuentes(
            "archivos/prueba_bases_datos.pdf",
            "archivos/prueba_bases_datos.mp3"
        )

        print("\nTEMA PRINCIPAL:")
        print(resultado.tema_principal)

        print("\nRESUMEN:")
        print(resultado.resumen)

        print("\nCONCEPTOS EXTRAIDOS:")

        for numero, concepto in enumerate(
            resultado.conceptos, start=1
        ):
            print(f"{numero}. {concepto}")

        # Guardar los resultados en JSON.
        carpeta = Path("resultados")
        carpeta.mkdir(exist_ok=True)

        ruta_salida = carpeta / "resultado_agente_1.json"

        with open(ruta_salida, "w", encoding="utf-8") as archivo:
            json.dump(
                resultado.model_dump(),
                archivo,
                ensure_ascii=False,
                indent=4
            )

        print("\nRESULTADOS GUARDADOS EN:")
        print(ruta_salida)

        print("\nPRUEBA FINALIZADA CORRECTAMENTE")

    except Exception as error:
        print("\nERROR EN EL AGENTE 1:")
        print(error)
