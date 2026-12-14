
import json
from pathlib import Path

from agentes.contratos import ResultadoAgente1
from agentes.agente_2_conceptos import construir_conceptos


if __name__ == "__main__":

    print("\n================================")
    print(" PRUEBA DEL AGENTE 2 - CRUCIGRAMIA")
    print("================================\n")

    try:
        # 1. Leer el resultado del Agente 1.
        ruta_entrada = Path(
            "resultados/resultado_agente_1.json"
        )

        if not ruta_entrada.exists():
            raise FileNotFoundError(
                "No existe el resultado del Agente 1."
            )

        datos = json.loads(
            ruta_entrada.read_text(encoding="utf-8")
        )

        resultado_agente1 = ResultadoAgente1.model_validate(datos)

        print("Tema:", resultado_agente1.tema_principal)
        print("Conceptos disponibles:", len(resultado_agente1.conceptos))

        # 2. Ejecutar el Agente 2.
        resultado = construir_conceptos(
            resultado_agente1,
            cantidad=8,
            nivel="basico"
        )

        # 3. Mostrar los resultados.
        print("\nCONCEPTOS SELECCIONADOS:\n")

        for numero, concepto in enumerate(
            resultado.conceptos, start=1
        ):
            print(f"{numero}. {concepto.termino}")
            print(f"   Definición: {concepto.definicion}")
            print(f"   Dificultad: {concepto.dificultad}\n")

        # 4. Guardar el resultado.
        carpeta = Path("resultados")
        carpeta.mkdir(exist_ok=True)

        ruta_salida = carpeta / "resultado_agente_2.json"

        ruta_salida.write_text(
            resultado.model_dump_json(indent=4),
            encoding="utf-8"
        )

        print("RESULTADO GUARDADO EN:")
        print(ruta_salida)

        print("\nAGENTE 2 FINALIZADO CORRECTAMENTE")

    except Exception as error:
        import traceback

        print("\nERROR EN EL AGENTE 2:")
        print("TIPO:", type(error).__name__)
        print("DETALLE:", repr(error))

        print("\nTRAZA COMPLETA:")
        traceback.print_exc()

