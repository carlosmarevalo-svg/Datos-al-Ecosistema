# Visualizador de Análisis Contractual – Documentación Breve

Este repositorio documenta el visualizador de análisis contractual basado en **Neo4j** y **NeoDash**. La solución obtiene datos del **SECOP II** mediante la API de Datos Abiertos, procesados previamente en una arquitectura desplegada en **Google Cloud Platform (GCP)** y cargados en un modelo de grafos que representa contratos, entidades, proveedores, territorios, categorías UNSPSC y registros de ejecución.

## Arquitectura General
- **Ingesta en GCP:** extracción, limpieza y carga automática desde Datos Abiertos.  
- **Base de Datos Neo4j:** almacenamiento en nodos y relaciones, consultas Cypher optimizadas.  
- **NeoDash:** tablero interactivo para visualización y análisis.

## Funcionalidad
El visualizador permite:
- Explorar concentración del gasto y tendencias temporales.  
- Analizar avance contractual (esperado vs. real).  
- Consultar contratación por categorías UNSPSC.  
- Identificar posibles vínculos entre proveedores.
    
## Cómo Usarlo
Acceda al tablero, aplique filtros globales (entidad, proveedor, territorio, año) y navegue gráficos, tablas y grafos según la necesidad analítica. Las visualizaciones se actualizan dinámicamente según los filtros activos.
