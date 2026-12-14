# CRUCIGRAMA_IA

## Sistema multiagente para la generación automática de crucigramas educativos

**Programa:** Tecnología en Análisis y Desarrollo de Software (ADSO)  
**Lenguaje:** Python 3.13  
**Entorno:** Visual Studio Code  
**Modelo de inteligencia artificial:** Qwen 2.5 1.5B  
**Motor de IA local:** Ollama

---

## 1. Descripción del proyecto

CrucigramIA es un sistema multiagente que permite generar crucigramas educativos automáticamente a partir de documentos PDF y archivos de audio MP3.

El sistema utiliza inteligencia artificial para analizar las fuentes, identificar conceptos relevantes, generar definiciones, construir una cuadrícula y producir un documento Microsoft Word.

## 2. Objetivo general

Implementar un sistema multiagente que procese documentos PDF y audios MP3 para generar crucigramas educativos parametrizados por cantidad de palabras y nivel de dificultad.

## 3. Arquitectura

El sistema está compuesto por cinco componentes:

- **Agente coordinador:** controla el flujo de ejecución.
- **Agente 1:** analiza documentos PDF y audios MP3.
- **Agente 2:** selecciona conceptos y genera definiciones.
- **Agente 3:** construye y numera la cuadrícula.
- **Agente 4:** genera el documento Word.

La comunicación se realiza mediante invocaciones directas y modelos de datos validados con Pydantic.

## 4. Tecnologías utilizadas

| Tecnología     | Función                |
|----------------|------------------------|
| Python         | Lenguaje principal     |
| Ollama         | Ejecución local de IA  |
| Qwen 2.5 1.5B  | Modelo de lenguaje     |
| Faster-Whisper | Transcripción de audio |
| PyAV           | Procesamiento de audio |
| PyPDF          | Lectura de PDF         |
| Pydantic       | Validación de datos    |
| python-docx    | Generación de Word     |
| Pytest         | Pruebas automatizadas  |

## 5. Requisitos previos

- Python 3.13.
- Visual Studio Code.
- Ollama instalado.
- Modelo Qwen 2.5 1.5B descargado.
- Archivos PDF y MP3 de entrada.

## 6. Instalación

### 6.1. Clonar o copiar el proyecto

Abrir la carpeta CrucigramIA en Visual Studio Code.

### 6.2. Crear el entorno virtual

```powershell
python -m venv .venv
```

### 6.3. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.4. Instalar las dependencias

```powershell
python -m pip install -r requirements.txt
```

### 6.5. Configurar Ollama

Descargar e instalar Ollama y ejecutar:

```powershell
ollama pull qwen2.5:1.5b
```

Comprobar la instalación:

```powershell
ollama list
```

### 6.6. Configurar variables de entorno

Copiar `.env.example` con el nombre `.env`.

La configuración contiene:

```dotenv
OLLAMA_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=qwen2.5:1.5b
```

El archivo `.env` no debe publicarse en el repositorio.

## 7. Ejecución del sistema

Colocar los archivos de entrada en la carpeta `archivos`.

Ejecutar el programa desde la terminal:

```powershell
python app.py --pdf archivos/prueba_bases_datos.pdf --mp3 archivos/prueba_bases_datos.mp3 --cantidad 8 --nivel basico
```

Los parámetros disponibles son:

- `--pdf`: ubicación del documento PDF.
- `--mp3`: ubicación del audio MP3.
- `--cantidad`: cantidad de palabras.
- `--nivel`: dificultad básica, media o avanzada.

Ejemplo para dificultad media:

```powershell
python app.py --pdf archivos/prueba_bases_datos.pdf --mp3 archivos/prueba_bases_datos.mp3 --cantidad 12 --nivel medio
```

Ejemplo para dificultad avanzada:

```powershell
python app.py --pdf archivos/prueba_bases_datos.pdf --mp3 archivos/prueba_bases_datos.mp3 --cantidad 18 --nivel avanzado
```

## 8. Resultados generados

Los resultados intermedios se almacenan en la carpeta `resultados`.

El documento Word se guarda en:

```text
documentos_generados/crucigrama.docx
```

El reporte final se almacena en:

```text
resultados/reporte_ejecucion.json
```

## 9. Pruebas automatizadas

Para ejecutar las pruebas:

```powershell
python -m pytest -v
```

Las pruebas implementadas verifican:

1. Dimensiones de la cuadrícula.
2. Ubicación correcta de las palabras.
3. Correspondencia entre pistas y respuestas.
4. Estructura del documento Word.

Resultado de la ejecución registrada: cuatro pruebas superadas.

## 10. Estructura del proyecto

```text
CrucigramIA/
│
├── agentes/
│   ├── agente_1_analizador.py
│   ├── agente_2_conceptos.py
│   ├── agente_3_crucigramas.py
│   ├── agente_4_word.py
│   ├── agente_coordinador.py
│   └── contratos.py
│
├── servicios/
│   ├── audio.py
│   ├── ia_local.py
│   └── pdf.py
│
├── archivos/
│
├── documentacion/
│   ├── arquitectura.md
│   └── diseño_tecnico.md
│
├── documentos_generados/
│
├── resultados/
│
├── tests/
│   └── test_crucigramia.py
│
├── .env.example
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## 11. Limitaciones y mejoras

- Verificar la calidad de las definiciones generadas por el modelo.
- Ampliar las pruebas con documentos y audios diferentes.
- Validar el comportamiento de los tres niveles de dificultad.
- Mejorar la distribución y presentación de la cuadrícula.
- Documentar y versionar los prompts utilizados.

## 12. Conclusión

CrucigramIA integra inteligencia artificial generativa, procesamiento de documentos, reconocimiento de voz y generación automática de documentos Word mediante una arquitectura multiagente coordinada.

El sistema busca facilitar la elaboración de material educativo mediante el procesamiento automático de fuentes documentales y de audio.