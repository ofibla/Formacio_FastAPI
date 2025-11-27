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
2. La API queda disponible en `http://localhost:8008`.
3. Documentación interactiva: `http://localhost:8008/docs`
