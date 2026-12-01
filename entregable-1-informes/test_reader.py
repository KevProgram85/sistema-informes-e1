from pathlib import Path
from app.reader import ErrorLecturaInforme, leer_cuerpo_informe

BASE_DIR = Path(__file__).resolve().parent
TEXTOS_DIR = BASE_DIR / "data" / "textos"

# 1. Caso correcto: lee un archivo existente y válido
texto = leer_cuerpo_informe("INF-2026-001", TEXTOS_DIR)
print("OK ->", texto[:80], "...")

# 2. Caso error: archivo que no existe
try:
    leer_cuerpo_informe("INF-9999-999", TEXTOS_DIR)
except ErrorLecturaInforme as e:
    print("Error esperado (inexistente):", e.status_code, e.motivo)