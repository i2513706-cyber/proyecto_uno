from pathlib import Path

import openpyxl
from filelock import FileLock, Timeout

INVENTARIO_PATH = Path("inventario.xlsx")
LOCK_PATH = Path("inventario.xlsx.lock")
COLUMNAS = {"codigo", "producto", "stock", "ubicacion"}
LOCK_TIMEOUT = 5


def _validar_columnas(ws):
    headers = {cell.value for cell in ws[1]}
    return COLUMNAS.issubset(headers)


def _buscar_fila(ws, producto):
    for row in ws.iter_rows(min_row=2, values_only=False):
        if row[1].value and row[1].value.strip().lower() == producto.strip().lower():
            return row
    return None


def validar_stock(producto: str, cantidad: int):
    lock = FileLock(str(LOCK_PATH), timeout=LOCK_TIMEOUT)
    try:
        with lock:
            if not INVENTARIO_PATH.exists():
                return {"error": "Archivo de inventario no encontrado"}, 500

            wb = openpyxl.load_workbook(INVENTARIO_PATH)
            ws = wb.active

            if not _validar_columnas(ws):
                wb.close()
                return {"error": "Formato de inventario inválido"}, 500

            row = _buscar_fila(ws, producto)
            if not row:
                wb.close()
                return {"error": "Producto no encontrado en inventario"}, 404

            stock_actual = int(row[2].value)
            ubicacion = row[3].value

            if stock_actual >= cantidad:
                row[2].value = stock_actual - cantidad
                wb.save(INVENTARIO_PATH)
                wb.close()
                return {
                    "producto": producto,
                    "stock_pedido": cantidad,
                    "ubicacion": ubicacion,
                    "estado": "picking_generado",
                }, 200

            wb.close()
            return {
                "producto": producto,
                "stock_disponible": stock_actual,
                "stock_solicitado": cantidad,
                "estado": "sin_stock",
                "mensaje": "Producto sin stock suficiente. Solicitar reposición.",
            }, 200

    except Timeout:
        return {"error": "Servicio ocupado, intente nuevamente"}, 503
    except Exception:
        return {"error": "Error interno del servidor"}, 500
