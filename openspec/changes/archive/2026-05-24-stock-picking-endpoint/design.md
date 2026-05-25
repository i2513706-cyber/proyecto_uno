## Context

Proyecto FastAPI con Python 3.13+ que actualmente expone un endpoint raíz (`GET /`). Se utiliza `uv` para gestión de dependencias. Existe un archivo `inventario.xlsx` en la raíz del proyecto con columnas: codigo, producto, stock, ubicacion. No hay dependencias para leer Excel actualmente. No se usa base de datos; el inventario se maneja por archivo plano Excel.

## Goals / Non-Goals

**Goals:**
- Implementar endpoint `POST /picking/validar` que recibe `producto` y `cantidad` como parámetros
- Leer y validar stock desde `inventario.xlsx`
- Si hay stock suficiente: restar del inventario y devolver orden de picking con producto, cantidad pedida y ubicación
- Si no hay stock suficiente: devolver mensaje de falta de stock con solicitud de reposición
- Agregar dependencias `openpyxl` y `filelock`

**Non-Goals:**
- No se implementa autenticación ni autorización
- No se persisten las órdenes de picking en base de datos
- No hay interfaz de usuario ni frontend

## Decisions

| Decisión | Opción elegida | Alternativas | Razón |
|---|---|---|---|---|
| Librería Excel | `openpyxl` | `pandas`, `xlrd` | `openpyxl` es liviana, no requiere pandas como dependencia pesada, y maneja `.xlsx` nativamente |
| Formato de request | JSON (`POST`) | Query params (`GET`) | POST es semánticamente correcto para una operación que produce un efecto (generar picking) |
| Sin base de datos | Archivo Excel directo | SQLite, PostgreSQL | El proyecto actual no tiene BD y el requerimiento explícita uso del Excel como fuente |
| Concurrencia | `filelock` | Lock manual, base de datos | `filelock` es simple, multiplataforma, y adecuado para baja concurrencia |

## Risks / Trade-offs

- **Archivo Excel puede estar abierto/bloqueado** → Usar `filelock` para acceso exclusivo y capturar errores
- **Formato de Excel puede cambiar** → Validar columnas esperadas al inicio
- **Baja concurrencia** → `filelock` con timeout corto (5s) es suficiente; si expira, responder 503
