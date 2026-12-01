import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import psycopg

from app.doc_generator import generar_docx_informe
from app.reader import ErrorLecturaInforme, leer_cuerpo_informe

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
TEXTOS_DIR = BASE_DIR / "data" / "textos"
PLANTILLA_PATH = BASE_DIR / "templates" / "plantilla_informe.docx"
SALIDAS_DIR = BASE_DIR / "outputs"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/informes_db",
)

app = FastAPI(title="Generador de Informes - Entregable 1")


def obtener_informe_db(codigo_informe: str) -> dict | None:
    query = """
        SELECT id, codigo_informe, titulo, fecha_emision, area, solicitante, responsable
        FROM informes
        WHERE codigo_informe = %s
    """
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(query, (codigo_informe.strip(),))
            row = cur.fetchone()
            if not row:
                return None
            return {
                "id": row[0],
                "codigo_informe": row[1],
                "titulo": row[2],
                "fecha_emision": str(row[3]),
                "area": row[4],
                "solicitante": row[5],
                "responsable": row[6],
            }


def registrar_historial_db(informe_id: int, nombre_archivo: str) -> None:
    query = """
        INSERT INTO historial_generacion (informe_id, archivo_generado)
        VALUES (%s, %s)
    """
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(query, (informe_id, nombre_archivo))
            conn.commit()


@app.get("/")
def inicio():
    return {
        "mensaje": "API del Entregable 1 activa",
        "ejemplo": "/informes/INF-2026-001/generar",
    }


@app.get("/informes/{codigo_informe}/generar")
def generar_informe(codigo_informe: str):
    informe = obtener_informe_db(codigo_informe)
    if not informe:
        raise HTTPException(
            status_code=404,
            detail=f"No existe un informe con el código '{codigo_informe}' en PostgreSQL.",
        )

    try:
        cuerpo = leer_cuerpo_informe(informe["codigo_informe"], TEXTOS_DIR)
    except ErrorLecturaInforme as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.motivo) from exc

    contexto = {
        "codigo_informe": informe["codigo_informe"],
        "titulo": informe["titulo"],
        "fecha_emision": informe["fecha_emision"],
        "area": informe["area"],
        "solicitante": informe["solicitante"],
        "responsable": informe["responsable"],
        "cuerpo": cuerpo,
        "conclusiones": (
            "Conclusión preliminar (Entregable 1): el flujo de datos desde PostgreSQL y "
            "el archivo de texto se ha procesado correctamente sin dependencia de IA."
        ),
        "recomendaciones": (
            "Recomendación preliminar (Entregable 1): validar el formato final del documento "
            "y preparar la integración de Qwen3-1.7B para el Entregable 2."
        ),
    }

    nombre_salida = f"{informe['codigo_informe']}.docx"
    ruta_salida = SALIDAS_DIR / nombre_salida

    if not PLANTILLA_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail="No se encontró la plantilla 'templates/plantilla_informe.docx'.",
        )

    generar_docx_informe(PLANTILLA_PATH, ruta_salida, contexto)
    registrar_historial_db(informe["id"], nombre_salida)

    return FileResponse(
        path=ruta_salida,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=nombre_salida,
    )