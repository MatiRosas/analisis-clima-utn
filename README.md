# Proyecto de Análisis de Cambios Climáticos - UTN
## Cátedra: Organización Empresarial (2026)

### Integrantes de la Célula de Trabajo:
* **P1 - Hugo Perez** (Configuración de Entorno e Infraestructura Inicial)
* **P2 - Paco Gomez** (Desarrollo del Script Lógico y Procesamiento de Métricas)
* **P3 - Luis Rodriguez** (Control de Calidad, QA y Documentación Técnica)

### Escenario Seleccionado:
* **Escenario A:** Análisis de Datos Climáticos (Global Temperature anomalies).

### Descripción del Dataset Utilizado:
El análisis se nutre del dataset 'Global Temperature' provisto por Datahub. Se procesaron los registros mensuales aislando de forma estricta la fuente **GISTEMP** (NASA) para evaluar las desviaciones métricas de temperatura globales sin mezclar metodologías de medición.

### Instrucciones de Ejecución:
Para reproducir localmente el análisis y el cálculo de indicadores, ejecute desde la terminal de comandos:
`python scripts/analisis_datos.py`

*Nota: Los resultados numéricos se imprimirán en consola y la ilustración evolutiva se exportará de forma automatizada a la carpeta `/resultados`.*
