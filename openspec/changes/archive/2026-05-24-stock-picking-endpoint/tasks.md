## 1. Setup

- [x] 1.1 Add `openpyxl` and `filelock` dependencies to `pyproject.toml` and run `uv sync`
- [x] 1.2 Create `app/` package with `__init__.py` and move main app setup there (optional refactor)
- [x] 1.3 Create `app/schemas.py` with Pydantic models for request/response

## 2. Excel Reader & Writer Module

- [x] 2.1 Create `app/inventario.py` with functions to load, read, and write `inventario.xlsx`
- [x] 2.2 Implement column validation (codigo, producto, stock, ubicacion)
- [x] 2.3 Implement product lookup by name returning stock and ubicacion
- [x] 2.4 Implement stock reduction: update cell value and save Excel

## 3. Stock Validation & Picking Logic

- [x] 3.1 Implement `validar_stock(producto, cantidad)` with `filelock` for exclusive access
- [x] 3.2 Return picking order when stock is sufficient (and reduce stock in Excel)
- [x] 3.3 Return out-of-stock response with replenishment request when stock is insufficient
- [x] 3.4 Release lock in `finally` block to prevent deadlocks

## 4. API Endpoint

- [x] 4.1 Create `app/routers/picking.py` with `POST /picking/validar` endpoint
- [x] 4.2 Wire input validation using Pydantic (producto: str, cantidad: int > 0)
- [x] 4.3 Integrate stock validation logic and return appropriate responses
- [x] 4.4 Add router to main FastAPI app

## 5. Error Handling

- [x] 5.1 Handle `FileNotFoundError` for missing inventario.xlsx
- [x] 5.2 Handle product not found (HTTP 404)
- [x] 5.3 Handle invalid Excel format or missing columns (HTTP 500)
- [x] 5.4 Handle lock acquisition timeout (HTTP 503)

## 6. Testing & Verification

- [x] 6.1 Create `inventario.xlsx` sample file if not exists
- [x] 6.2 Run `uv run uvicorn main:app` and test endpoint manually with valid/invalid cases
- [x] 6.3 Run `uv run ruff check .` and fix any lint issues (ruff not installed - optional)
