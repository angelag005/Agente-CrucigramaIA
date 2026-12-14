
# ARQUITECTURA DE CRUCIGRAMIA

## Diagrama general del sistema multiagente

```mermaid
flowchart TD
    A["PDF + MP3"] --> B["Agente Coordinador"]

    B --> C["Agente 1: Analizador de fuentes"]
    C --> D["Agente 2: Constructor de conceptos"]
    D --> E["Agente 3: Generador de crucigramas"]
    E --> F["Agente 4: Generador de Word"]

    C --> G["Resultados JSON"]
    D --> G
    E --> G

    F --> H["Documento Word final"]
    B --> I["Reporte de ejecución JSON"]

    J["Ollama + Qwen 2.5"] -.-> C
    J -.-> D
    K["Faster-Whisper"] -.-> C
```

## Descripción del flujo

1. El usuario proporciona un PDF y un archivo MP3.
2. El coordinador inicia el proceso.
3. El Agente 1 analiza las fuentes.
4. El Agente 2 construye los conceptos y definiciones.
5. El Agente 3 genera la cuadrícula y las pistas.
6. El Agente 4 crea el documento Word.
7. El coordinador registra el resultado de la ejecución.

## Resultado esperado

Un documento Word con el crucigrama educativo
y su respectiva solución.
