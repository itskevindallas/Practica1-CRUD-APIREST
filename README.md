# Práctica 1 – API REST CRUD de Productos (Django REST Framework)

## Requisitos
- Python 3.10+
- pip
- (Opcional) virtualenv

## Setup rápido
```bash
git init
git checkout -b feature/practica1-crud

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install django djangorestframework
cd app
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

## Endpoints
- `GET /productos`
- `GET /productos/:id`
- `POST /productos`
- `PUT /productos/:id`
- `DELETE /productos/:id`

### Paginación y ordenamiento
- `?page=1&limit=10`
- `?sort=precio,desc` (también vale `nombre,asc`, `creado_en,desc`)
- DRF nativo: `?ordering=precio` o `?ordering=-precio`

## Validaciones
- `nombre` requerido (no vacío).
- `precio > 0`.
- `stock ≥ 0`.
- `nombre` único → 409 Conflict en creación/actualización.

## Formato de respuestas
- Éxito:
```json
{ "success": true, "data": { ... }, "meta": { ...Opcional... } }
```
- Error:
```json
{
  "success": false,
  "error": { "type": "NombreDeError", "detail": { ...mensaje(s)... } }
}
```

## Ejemplos con curl
```bash
# Crear
curl -X POST http://localhost:8000/productos/   -H "Content-Type: application/json"   -d '{ "nombre": "Teclado Mecánico", "precio": 899.90, "stock": 5 }'

# Listar (página 1, 10 por página, orden por precio desc)
curl "http://localhost:8000/productos/?page=1&limit=10&sort=precio,desc"

# Obtener por id
curl "http://localhost:8000/productos/1/"

# Actualizar (PUT)
curl -X PUT http://localhost:8000/productos/1/   -H "Content-Type: application/json"   -d '{ "nombre": "Teclado 60%", "precio": 799.90, "stock": 10 }'

# Borrar
curl -X DELETE "http://localhost:8000/productos/1/"
```

### Respuestas de ejemplo

**POST /productos/**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "nombre": "leche",
    "precio": "25",
    "stock": 5,
    "creado_en": "2025-09-03T17:00:00Z"
  }
}
```

**GET /productos?page=1&limit=10&sort=precio,desc**
```json
{
  "success": true,
  "data": [
    { "id": 2, "nombre": "huevo", "precio": "25", "stock": 500, "creado_en": "..." },
    { "id": 1, "nombre": "leche", "precio": "55", "stock": 10, "creado_en": "..." }
  ],
  "meta": { "count": 2, "next": null, "previous": null, "page": 1, "limit": 10 }
}
```

**Errores estándar**

- 400 Bad Request (validación):
```json
{
  "success": false,
  "error": { "type": "ValidationError", "detail": { "precio": ["El precio debe ser mayor a 0."] } }
}
```
- 404 Not Found:
```json
{ "success": false, "error": { "type": "NotFound", "detail": "No encontrado." } }
```
- 409 Conflict (duplicado de nombre):
```json
{ "success": false, "error": { "type": "ConflictError", "detail": "Ya existe un producto con ese nombre." } }
```
- 500 Internal Server Error: formato similar con `type` y `detail`.

## Colección Postman
Importa `postman_collection.json` y ajusta la variable `baseUrl` si es necesario.

```

