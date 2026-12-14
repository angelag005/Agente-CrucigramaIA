
from agentes.agente_coordinador import ejecutar_sistema


if __name__ == "__main__":

    print("\n================================")
    print(" PRUEBA DEL COORDINADOR")
    print("================================\n")

    try:

        resultado = ejecutar_sistema(
            ruta_pdf="archivos/prueba_bases_datos.pdf",
            ruta_mp3="archivos/prueba_bases_datos.mp3",
            cantidad=8,
            nivel="basico"
        )

        print("\nSISTEMA EJECUTADO CORRECTAMENTE")

        print("\nREPORTE FINAL:")

        for clave, valor in resultado.items():
            print(f"{clave}: {valor}")

    except Exception as error:

        print("\nERROR DEL SISTEMA:")
        print(type(error).__name__)
        print(error)
