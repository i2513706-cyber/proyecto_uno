## ADDED Requirements

### Requirement: Validar stock y generar orden de picking
El sistema SHALL recibir una solicitud POST en `/picking/validar` con `producto` (string) y `cantidad` (integer positivo). Debe leer el archivo `inventario.xlsx`, buscar el producto por nombre y determinar si hay stock suficiente. Si hay stock, debe restarlo del archivo y devolver la orden de picking.

#### Scenario: Stock suficiente genera picking y descuenta stock
- **WHEN** se envía `POST /picking/validar` con `{"producto": "Laptop", "cantidad": 5}` y el archivo `inventario.xlsx` contiene un registro con `producto: "Laptop"`, `stock: 10`, `ubicacion: "A-01"`
- **THEN** el sistema responde con HTTP 200 y un JSON `{"producto": "Laptop", "stock_pedido": 5, "ubicacion": "A-01", "estado": "picking_generado"}`, y el archivo `inventario.xlsx` queda con `stock: 5` para ese producto

#### Scenario: Stock insuficiente notifica falta
- **WHEN** se envía `POST /picking/validar` con `{"producto": "Laptop", "cantidad": 15}` y el archivo `inventario.xlsx` contiene `stock: 10`
- **THEN** el sistema responde con HTTP 200 y un JSON `{"producto": "Laptop", "stock_disponible": 10, "stock_solicitado": 15, "estado": "sin_stock", "mensaje": "Producto sin stock suficiente. Solicitar reposición."}`

#### Scenario: Producto no encontrado en inventario
- **WHEN** se envía `POST /picking/validar` con `{"producto": "ProductoInexistente", "cantidad": 1}` y el producto no existe en `inventario.xlsx`
- **THEN** el sistema responde con HTTP 404 y un JSON `{"error": "Producto no encontrado en inventario"}`

#### Scenario: Validación de entrada - cantidad inválida
- **WHEN** se envía `POST /picking/validar` con `{"producto": "Laptop", "cantidad": 0}` o `"cantidad": -5`
- **THEN** el sistema responde con HTTP 422 y un error de validación indicando que cantidad debe ser un entero positivo

#### Scenario: Archivo Excel no encontrado
- **WHEN** se envía `POST /picking/validar` y el archivo `inventario.xlsx` no existe en la ruta esperada
- **THEN** el sistema responde con HTTP 500 y un JSON `{"error": "Archivo de inventario no encontrado"}`
