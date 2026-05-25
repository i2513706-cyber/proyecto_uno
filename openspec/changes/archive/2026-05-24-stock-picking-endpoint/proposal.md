## Why

Actualmente no existe un endpoint que automatice la validación de stock y generación de órdenes de picking en el sistema. El proceso manual de verificar inventario en el archivo Excel y crear picking orders es propenso a errores y consume tiempo. Este cambio permite consultar stock en tiempo real desde el archivo `inventario.xlsx` y generar automáticamente una orden de picking cuando hay disponibilidad, o notificar falta de stock cuando no la hay.

## What Changes

- Nuevo endpoint `POST /picking/validar` que recibe nombre de producto y cantidad solicitada
- Lógica de lectura y consulta del archivo Excel `inventario.xlsx`
- Generación de orden de picking (producto, stock pedido, ubicación) cuando hay stock suficiente
- Respuesta de falta de stock con solicitud de reposición cuando no hay disponibilidad
- Dependencia `openpyxl` agregada para manipulación de archivos Excel

## Capabilities

### New Capabilities
- `stock-picking-validacion`: Endpoint que valida stock en `inventario.xlsx` y genera orden de picking o notifica falta de stock

### Modified Capabilities
<!-- No existing capabilities are being modified -->

## Impact

- `main.py`: nuevo endpoint `POST /picking/validar`
- `pyproject.toml`: nueva dependencia `openpyxl`
- `inventario.xlsx`: archivo fuente de datos de inventario (ya existe en el proyecto)
