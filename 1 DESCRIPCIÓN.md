# Visualizador de Análisis Contractual – Documentación General

Este repositorio contiene la documentación del visualizador de análisis contractual desarrollado sobre **Neo4j** y **NeoDash**, utilizando datos del **SECOP II** obtenidos mediante la API de **Datos Abiertos**.  
La ingesta, transformación y carga de los datos se ejecuta dentro de una arquitectura desplegada en **Google Cloud Platform (GCP)**, garantizando actualización continua, seguridad en el manejo de credenciales y escalabilidad del proceso.

---

## 🏗️ Arquitectura General

### 1. Ingesta y Procesamiento en GCP
El flujo inicia en GCP mediante funciones, contenedores o DAGs que:

- Consultan la API de Datos Abiertos usando autenticación segura.  
- Realizan limpieza, normalización y transformación de los datos.  
- Gestionan cargas incrementales o completas según el dataset.  
- Envían los resultados hacia Neo4j mediante su endpoint transaccional.

Todas las credenciales se manejan mediante **variables de entorno** o **Secret Manager**.

### 2. Base de Datos en Neo4j
La información se modela en un grafo que incluye:

- Contratos  
- Entidades  
- Proveedores  
- Categorías UNSPSC  
- Ciudades y departamentos  
- Ejecución contractual (avances reales y esperados)

El modelo aprovecha relaciones como `DE_ENTIDAD`, `DE_PROVEEDOR`, `PRODUCTO`, `AVANCES_DE` y otras que permiten análisis estructurales no posibles en modelos tabulares tradicionales.

### 3. Visualización con NeoDash
NeoDash actúa como la capa analítica del sistema.  
El visualizador combina:

- Gráficos temporales  
- Tablas detalladas  
- Grafos interactivos  
- Proyecciones automáticas  
- Paneles comparativos y filtros globales

Cada componente se alimenta directamente de consultas **Cypher** optimizadas.

---

## 📊 Funcionalidad del Visualizador

El tablero ofrece tres grupos principales de análisis:

### 1. Análisis del Gasto
- Valor total contratado  
- Número de contratos  
- Contratos en ejecución  
- Top 500 contratos más costosos  
- Tendencias temporales por año y mes  
- Proyecciones a 3 meses  
- Análisis por categorías UNSPSC  

### 2. Avance Contractual
- Cumplimiento anual (esperado vs. real)  
- Comportamiento mensual del cumplimiento  
- Tabla del último avance por contrato con enlace a SECOP II  
- Grafo de cumplimiento por proveedor  

### 3. Ecosistema del Proveedor
- Análisis de coincidencias entre proveedores  
- Detección de vínculos basados en:
  - correos  
  - teléfonos  
  - direcciones  
  - representantes legales  
- Construcción automática de redes de hasta tres niveles  

---

## 🧭 Cómo Usarlo

1. Acceda al tablero desde la URL institucional.  
2. Utilice los **filtros globales** para seleccionar entidad, proveedor, año, UNSPSC, ciudad o departamento.  
3. Explore cada módulo:
   - Haga clic en nodos y gráficos para ver detalles.  
   - Ordene tablas según criterios de interés.  
   - Use zoom y desplazamiento en grafos grandes.  
   - Acceda directamente a los contratos mediante los enlaces a SECOP II.  
4. Para un análisis completo, combine:
   - Tendencias del gasto  
   - Cumplimiento de la ejecución  
   - Redes de proveedores  

---

## 🎯 Propósito del Proyecto

El visualizador permite comprender mejor la dinámica contractual, revelar patrones complejos, identificar riesgos, apoyar auditorías y fortalecer la toma de decisiones en entidades públicas. La integración entre Neo4j, GCP y NeoDash ofrece una plataforma robusta, flexible y orientada al análisis profundo del ecosistema de contratación.

