# TrendScope · Equipo XURCA

Prototipo para explorar tendencias en datos de observación de la Tierra, desarrollado en el contexto de NASA Space Apps Challenge. La aplicación permite seleccionar una variable, un área y un intervalo temporal para explorar los resultados mediante mapas y gráficos.

## Asistente conversacional

El asistente guía la consulta de datos y ayuda a interpretar los resultados del análisis. La contribución de Juan Ignacio Bilbao se centró en el desarrollo y la integración de ese asistente mediante una API.

## Arquitectura documentada

| Componente | Evidencia en el proyecto |
| --- | --- |
| Interfaz | Svelte y Vite. Los registros identifican el componente `src/lib/components/Assistant.svelte`. |
| Aplicación de escritorio | Tauri, con un directorio `src-tauri/` y versiones beta empaquetadas como instaladores MSI. |
| Procesamiento geoespacial | Python. Los registros de ejecución muestran el uso de Rasterio. |

## Demo de portafolio

El archivo `assistant.py` es una reconstrucción posterior e independiente del asistente. Reproduce el flujo de recibir una consulta, recuperar un resultado de análisis estructurado y convertirlo en una explicación breve. Usa datos ficticios y respuestas mediante reglas. Funciona sin conexión, credenciales ni dependencias externas. El prototipo del equipo integraba su asistente mediante una API.

Desde la raíz del repositorio, con Python 3:

```sh
python assistant.py "¿Qué pasó con la temperatura?"
python assistant.py "¿Es significativa la tendencia de precipitación?"
```

`analisis.json` contiene resultados sintéticos ya calculados. La demo indica la región, el período y la unidad, y explica la significancia al nivel fijado para el ejemplo. Al recibir una variable que falta, informa qué consultas admite.

El código fuente original de la aplicación y sus instrucciones de compilación quedan pendientes de recuperar.

## Créditos

Proyecto colaborativo del equipo XURCA.

