from pathlib import Path


class ErrorLecturaInforme(Exception):
    """Excepción controlada cuando falla la lectura del archivo .txt del informe."""

    def __init__(self, codigo: str, motivo: str, status_code: int = 400):
        self.codigo = codigo
        self.motivo = motivo
        self.status_code = status_code
        super().__init__(f"[{codigo}] {motivo}")


def leer_cuerpo_informe(codigo_informe: str, directorio_base: Path) -> str:
    codigo_limpio = codigo_informe.strip()
    if not codigo_limpio:
        raise ErrorLecturaInforme(
            codigo_informe,
            "El código de informe está vacío.",
            status_code=400,
        )

    ruta_archivo = directorio_base / f"{codigo_limpio}.txt"

    # 1. Archivo inexistente
    if not ruta_archivo.exists() or not ruta_archivo.is_file():
        raise ErrorLecturaInforme(
            codigo_limpio,
            f"No existe el archivo de texto '{ruta_archivo.name}'.",
            status_code=404,
        )

    # 2. Codificación inválida (se exige UTF-8)
    try:
        contenido = ruta_archivo.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ErrorLecturaInforme(
            codigo_limpio,
            f"Codificación inválida en '{ruta_archivo.name}' (debe ser UTF-8): {exc.reason}.",
            status_code=422,
        ) from exc

    # 3. Archivo vacío o solo con espacios en blanco
    if not contenido.strip():
        raise ErrorLecturaInforme(
            codigo_limpio,
            f"El archivo '{ruta_archivo.name}' está vacío.",
            status_code=422,
        )

    return contenido.strip()