
# CRUCIGRAMIA
## Documento técnico de diseño

**Programa:** Tecnología en Análisis y Desarrollo de Software (ADSO).

**Proyecto:** Sistema multiagente para la generación automática de crucigramas educativos.

**Lenguaje de programación:** Python.

**Entorno de desarrollo:** Visual Studio Code.

---

# 1. Descripción del problema

La elaboración manual de crucigramas educativos requiere leer
documentos, escuchar audios, identificar conceptos, redactar
definiciones, organizar palabras y construir cuadrículas.

Este proceso consume tiempo y puede producir errores en las
respuestas, las pistas y la numeración.

CrucigramIA busca automatizar este procedimiento mediante
inteligencia artificial generativa y una arquitectura multiagente.

El sistema recibe un documento PDF y un audio MP3, analiza
su contenido, identifica conceptos relevantes, construye
un crucigrama y genera un documento Microsoft Word.

# 2. Objetivo general

Diseñar e implementar un sistema multiagente que procese
documentos PDF y archivos de audio MP3 para generar
automáticamente crucigramas educativos parametrizados
por cantidad de palabras y nivel de dificultad.

# 3. Arquitectura del sistema

CrucigramIA utiliza una arquitectura multiagente coordinada.

El sistema está compuesto por cuatro agentes especializados
y un agente coordinador.

## 3.1. Agente 1: Analizador de fuentes

Responsabilidades:

- Extraer texto de documentos PDF.
- Transcribir archivos de audio MP3.
- Analizar la información obtenida.
- Identificar la temática principal.
- Generar un resumen y conceptos relevantes.

## 3.2. Agente 2: Constructor de conceptos

Responsabilidades:

- Recibir los resultados del Agente 1.
- Seleccionar los conceptos necesarios.
- Elaborar definiciones.
- Asignar niveles de dificultad.
- Generar una salida estructurada.

## 3.3. Agente 3: Generador de crucigramas

Responsabilidades:

- Recibir conceptos y definiciones.
- Organizar las palabras horizontal y verticalmente.
- Construir la cuadrícula.
- Calcular posiciones y numeración.
- Generar las pistas.
- Crear la cuadrícula resuelta.

## 3.4. Agente 4: Generador de Word

Responsabilidades:

- Recibir la información del Agente 3.
- Crear el documento Microsoft Word.
- Generar la primera página con la cuadrícula vacía y pistas.
- Generar la segunda página con la solución.

## 3.5. Agente coordinador

Responsabilidades:

- Recibir los archivos de entrada.
- Controlar el orden de ejecución.
- Invocar los cuatro agentes.
- Validar las salidas intermedias.
- Gestionar los errores.
- Generar el reporte de ejecución.

# 4. Comunicación entre agentes

Los agentes se comunican mediante invocaciones
directas coordinadas por el agente principal.

La información se estructura mediante modelos
de datos definidos con Pydantic.

Los resultados también se almacenan en archivos JSON
para facilitar su consulta y trazabilidad.

# 5. Tecnologías utilizadas

| Tecnología     | Utilidad                         |
|:---------------|:---------------------------------|
| Python         | Lenguaje principal               |
| Ollama         | Ejecución local del modelo de IA |
| Qwen 2.5 1.5B  | Generación de lenguaje           |
| Faster-Whisper | Transcripción de audio           |
| PyAV           | Procesamiento de audio           |
| PyPDF          | Extracción de PDF                |
| Pydantic       | Validación de datos              |
| python-docx    | Generación de Word               |
| Pytest         | Pruebas automatizadas            |


# 6. Pruebas automatizadas

Se implementaron cuatro pruebas con Pytest:

1. Validación de dimensiones de la cuadrícula.
2. Validación de ubicación de las palabras.
3. Correspondencia entre pistas y respuestas.
4. Validación de estructura del documento Word.

Resultado registrado:

4 pruebas superadas.

# 7. Limitaciones y oportunidades de mejora

Esta sección se completará después de verificar
el comportamiento del sistema con diferentes fuentes,
niveles de dificultad y condiciones de error.

# 8. Conclusiones

CrucigramIA integra agentes especializados para
automatizar el procesamiento de documentos y audio,
la generación de conceptos, la construcción de
crucigramas y su exportación a Microsoft Word.
