from pathlib import Path
from app.doc_generator import generar_docx_informe

BASE_DIR = Path(__file__).resolve().parent
plantilla = BASE_DIR / "templates" / "plantilla_informe.docx"
salida = BASE_DIR / "outputs" / "prueba_INF-2026-001.docx"

contexto_prueba = {
    "codigo_informe": "INF-2026-001",
    "titulo": "Diagnóstico de disponibilidad de servidores en sala de cómputo",
    "fecha_emision": "2026-11-10",
    "area": "Infraestructura y Redes",
    "solicitante": "Dirección Académica",
    "responsable": "Kevin Gutiérrez",
    "cuerpo": (
        "Durante la inspección técnica realizada en la sala de cómputo se evaluó "
        "el estado operativo de los servidores locales y los puntos de acceso."
    ),
    "conclusiones": "Conclusión de prueba para validar la plantilla.",
    "recomendaciones": "Recomendación de prueba para validar la plantilla.",
}

archivo_creado = generar_docx_informe(plantilla, salida, contexto_prueba)
print("Documento generado en:", archivo_creado)