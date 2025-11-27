# Form_FastAPI

Proyecto FastAPI para gestión de libros (CRUD) con estructura modular, Docker y SQLAlchemy. Incluye rutas, modelos, repositorios y servicios organizados por dominio.

## Descripción
- Objetivo: exponer una API REST para crear, leer, actualizar y eliminar libros.
- Tecnologías: `FastAPI`, `Pydantic`, `Starlette`, `SQLAlchemy`.
- Despliegue: `Docker` y `docker-compose` incluidos. También puede ejecutarse localmente con un entorno virtual.

## Estructura
- `app/main.py`: punto de entrada FastAPI y registro de rutas.
- `app/config/db.py`: configuración de base de datos.
- `app/modules/books/`: módulo de libros.
	- `models/BookModel.py`: modelo ORM de libro.
	- `schemas/BookSchema.py`: esquemas Pydantic (request/response).
	- `repositories/BookRepository.py`: acceso a datos.
	- `services/BookService.py`: lógica de negocio.
	- `routes/BookRoutes.py`: endpoints del módulo.
	- `policies/BookPolicy.py`: reglas/validaciones de dominio.
	- `dependencies.py`: dependencias comunes del módulo.
- `Dockerfile`, `docker-compose.yml`: contenedores y orquestación.
- `requirements.txt`: dependencias Python.

## Requisitos
- Docker y Docker Compose (recomendado), o Python 3.12+.
- Acceso a una base de datos soportada por SQLAlchemy (por defecto, se puede usar SQLite si está configurado así en `app/config/db.py`).

## Configuración
- Variables de entorno típicas (ajústalas según tu `db.py`):
	- `DATABASE_URL`: cadena de conexión (ej. `sqlite:///./app.db` o `postgresql+psycopg2://user:pass@host:5432/db`).
	- Si usas Postgres en Docker, agrega el servicio en `docker-compose.yml` y apunta `DATABASE_URL` a ese contenedor.

## Ejecución con Docker
1. Construir y levantar servicios:
	 ```bash
	 docker-compose up --build
	 ```
2. La API queda disponible en `http://localhost:8000`.
3. Documentación interactiva: `http://localhost:8000/docs` y `http://localhost:8000/redoc`.

## Ejecución local (sin Docker)
Hay un entorno virtual en `FastApi_Crud/`. Si prefieres uno nuevo, puedes crearlo; si no, usa el existente.

- Opción A: usar venv existente (ajusta rutas según tu sistema):
	```bash
	source FastApi_Crud/bin/activate
	pip install -r requirements.txt
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
	```

- Opción B: crear venv nuevo:
	```bash
	python3 -m venv .venv
	source .venv/bin/activate
	pip install -r requirements.txt
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
	```

## Endpoints (módulo libros)
Nota: las rutas exactas pueden variar según cómo `BookRoutes.py` registra los paths; normalmente se usa un prefijo tipo `/books`.

- Crear libro:
	```bash
	curl -X POST http://localhost:8000/books \
		-H "Content-Type: application/json" \
		-d '{"title":"Titulo","author":"Autor","year":2024}'
	```

- Listar libros:
	```bash
	curl http://localhost:8000/books
	```

- Obtener libro por ID:
	```bash
	curl http://localhost:8000/books/1
	```

- Actualizar libro:
	```bash
	curl -X PUT http://localhost:8000/books/1 \
		-H "Content-Type: application/json" \
		-d '{"title":"Nuevo titulo","author":"Autor","year":2025}'
	```

- Eliminar libro:
	```bash
	curl -X DELETE http://localhost:8000/books/1
	```

## Desarrollo
- Hot-reload: `uvicorn app.main:app --reload`.
- Formato y calidad (opcional): instala herramientas como `black`, `ruff`.
- Estructura modular: al añadir nuevos dominios, replica el patrón de `books/`.

## Testing
- Si existen tests, ejecútalos con `pytest`:
	```bash
	pip install pytest
	pytest -q
	```

## Troubleshooting
- Puerto ocupado 8000: cambia `--port` en el comando uvicorn o en `docker-compose.yml`.
- Conexión DB: verifica `DATABASE_URL` y que el servicio esté accesible.
- ImportErrors: confirma la activación del entorno virtual correcto y dependencias instaladas.

## Licencia
Este proyecto es de uso interno/educativo. Ajusta esta sección según tus necesidades.
