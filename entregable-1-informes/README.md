# Sistema de Generación de Informes — Entregable 1

Backend en **FastAPI** conectado a **PostgreSQL 18** que consulta los metadatos de un informe, lee su cuerpo desde un archivo `.txt` local (`UTF-8`) y genera automáticamente un documento `.docx` a partir de una plantilla con marcadores **Jinja2** (`docxtpl`), registrando la operación en una tabla de auditoría.

## Estructura del proyecto

```text
entregable-1-informes/
├── app/
│   ├── __init__.py
│   ├── doc_generator.py
│   ├── main.py
│   └── reader.py
├── data/
│   └── textos/
│       └── INF-2026-001.txt
├── outputs/
├── sql/
│   └── 01_init_informes.sql
├── templates/
│   └── plantilla_informe.docx
├── .env
└── README.md

Requisitos previos
Python 3.10 o superior

PostgreSQL 18 en ejecución en localhost:5432

Instalación y puesta en marcha
Crear la base de datos y tablas en PostgreSQL:
Crea la base de datos informes_db y ejecuta el script sql/01_init_informes.sql para crear las tablas informes y historial_generacion e insertar los registros de prueba.

Configurar las variables de entorno:

Crea el archivo .env en la raíz del proyecto con la cadena de conexión a PostgreSQL:

DATABASE_URL=postgresql://postgres:kevinmago19@localhost:5432/informes_db

Instalar dependencias:

pip install fastapi uvicorn psycopg[binary] python-dotenv docxtpl

Iniciar el servidor FastAPI:

uvicorn app.main:app --reload


Uso
Abre la documentación interactiva en el navegador: http://127.0.0.1:8000/docs

Ejecuta el endpoint GET /informes/{codigo_informe}/generar con un código válido (por ejemplo, INF-2026-001, INF-2026-002 o INF-2026-003).

El sistema descargará el archivo .docx generado, lo guardará en outputs/ y registrará el evento en historial_generacion.
Nota sobre datos

Los registros de prueba y textos de los informes utilizados en este entregable corresponden a datos simulados de dominio técnico/operativo con fines académicos.