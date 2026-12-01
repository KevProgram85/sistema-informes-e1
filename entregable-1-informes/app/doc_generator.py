from pathlib import Path
from docxtpl import DocxTemplate


def generar_docx_informe(
    plantilla_path: Path,
    salida_path: Path,
    contexto: dict,
) -> Path:
    salida_path.parent.mkdir(parents=True, exist_ok=True)
    doc = DocxTemplate(str(plantilla_path))
    doc.render(contexto)
    doc.save(str(salida_path))
    return salida_path