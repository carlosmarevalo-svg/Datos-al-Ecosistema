import os
import json
import requests
from datetime import datetime
from sodapy import Socrata
from neo4j import GraphDatabase


# ------------------------------------------------------------
# 1. VARIABLES DE ENTORNO (NO SE EXPONEN EN EL CÓDIGO)
# ------------------------------------------------------------

SOCRATA_DOMAIN = os.environ.get("SOCRATA_DOMAIN")                    
SOCRATA_DATASET_ID = os.environ.get("SOCRATA_DATASET_ID")            
SOCRATA_APP_TOKEN = os.environ.get("SOCRATA_APP_TOKEN")
SOCRATA_USER = os.environ.get("SOCRATA_USER")
SOCRATA_PASSWORD = os.environ.get("SOCRATA_PASSWORD")

NEO4J_URI = os.environ.get("NEO4J_URI")
NEO4J_USER = os.environ.get("NEO4J_USER")
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD")


# ------------------------------------------------------------
# 2. FUNCIÓN: DESCARGA DATOS DESDE DATOS ABIERTOS
# ------------------------------------------------------------

def fetch_data(limit=50000, where=None):
    """
    Descarga datos desde la API de Socrata.
    - limit define el máximo de filas por llamada.
    - where permite ingestas incrementales.
    """

    client = Socrata(
        SOCRATA_DOMAIN,
        SOCRATA_APP_TOKEN,
        username=SOCRATA_USER,
        password=SOCRATA_PASSWORD,
        timeout=60
    )

    print("Descargando datos desde Datos Abiertos…")

    results = client.get(
        SOCRATA_DATASET_ID,
        limit=limit,
        where=where
    )

    print(f"{len(results)} registros descargados.")
    return results


# ------------------------------------------------------------
# 3. FUNCIÓN: NORMALIZACIÓN/CLEANING SIMPLE
# ------------------------------------------------------------

def clean_record(r):
    """
    Normaliza campos esenciales.
    Es posible extender esta función según reglas específicas del visualizador.
    """
    valor = None
    try:
        valor = float(r["valor_contrato"]) if r.get("valor_contrato") else None
    except (ValueError, TypeError):
        valor = None

    return {
        "id_contrato": r.get("id_contrato"),
        "entidad": r.get("entidad"),
        "proveedor": r.get("proveedor"),
        "departamento": r.get("departamento"),
        "ciudad": r.get("ciudad"),
        "valor_contrato": valor,
        "fecha_firma": r.get("fecha_firma"),
        "cod_categoria_principal": r.get("cod_categoria_principal")
    }


# ------------------------------------------------------------
# 4. FUNCIÓN: CARGA DE DATOS A NEO4J
# ------------------------------------------------------------

def load_to_neo4j(records):
    """
    Inserta o actualiza nodos CONTRACTOS y sus atributos.
    Las relaciones se crean luego con jobs dedicados.
    """

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    cypher = """
    UNWIND $batch AS row
    MERGE (c:CONTRATOS {id_contrato: row.id_contrato})
    SET c.Entidad = row.entidad,
        c.Proveedor = row.proveedor,
        c.Departamento = row.departamento,
        c.Ciudad = row.ciudad,
        c.Valor_Contrato = row.valor_contrato,
        c.Fecha_Firma = row.fecha_firma,
        c.Cod_Categoria_Principal = row.cod_categoria_principal
    """

    with driver.session() as session:
        batch_size = 1000
        total = len(records)

        print("Cargando datos en Neo4j…")

        for i in range(0, total, batch_size):
            chunk = records[i:i + batch_size]
            session.run(cypher, batch=chunk)

    print(f"{total} registros cargados en Neo4j.")


# ------------------------------------------------------------
# 5. FLUJO PRINCIPAL
# ------------------------------------------------------------

def run_ingestion(where_clause="fecha_firma >= '2023-01-01'"):
    """
    Flujo completo:
    1. Descarga desde datos abiertos.
    2. Limpieza.
    3. Carga a Neo4j.
    """
    raw_data = fetch_data(where=where_clause)
    cleaned = [clean_record(r) for r in raw_data]

    load_to_neo4j(cleaned)

    print("Ingesta completada correctamente.")


# ------------------------------------------------------------
# EJECUCIÓN DIRECTA (útil para pruebas locales)
# ------------------------------------------------------------

if __name__ == "__main__":
    run_ingestion()