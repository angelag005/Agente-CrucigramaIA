
import json
from pathlib import Path

from agentes.contratos import ResultadoAgente2
from agentes.agente_3_crucigramas import generar_crucigrama


if __name__ == "__main__":

    print("\n================================")
    print(" PRUEBA DEL AGENTE 3 - CRUCIGRAMIA")
    print("================================\n")

    try:

        # Leer resultado del Agente 2.
        ruta_entrada = Path(
            "resultados/resultado_agente_2.json"
        )

        if not ruta_entrada.exists():
            raise FileNotFoundError(
                "No existe el resultado del Agente 2."
            )

        datos = json.loads(
            ruta_entrada.read_text(encoding="utf-8")
        )

        resultado_agente2 = ResultadoAgente2.model_validate(
            datos
        )

        print("Tema:", resultado_agente2.tema_principal)
        print("Conceptos:", len(resultado_agente2.conceptos))

        # Ejecutar Agente 3.
        resultado = generar_crucigrama(
            resultado_agente2
        )

        # Mostrar cuadrícula vacía.
        print("\nCUADRICULA VACIA:\n")

        for fila in resultado.cuadricula_vacia:
            print(" ".join(fila))

        # Mostrar pistas.
        print("\nPISTAS HORIZONTALES:")

        for pista in resultado.pistas_horizontales:
            print(pista)

        print("\nPISTAS VERTICALES:")

        for pista in resultado.pistas_verticales:
            print(pista)

        # Guardar resultado.
        ruta_salida = Path(
            "resultados/resultado_agente_3.json"
        )

        ruta_salida.write_text(
            resultado.model_dump_json(indent=4),
            encoding="utf-8"
        )

        print("\nRESULTADO GUARDADO EN:")
        print(ruta_salida)

        print("\nAGENTE 3 FINALIZADO CORRECTAMENTE")

    except Exception as error:

        import traceback

        print("\nERROR EN EL AGENTE 3:")
        print("TIPO:", type(error).__name__)
        print("DETALLE:", repr(error))

        traceback.print_exc()
