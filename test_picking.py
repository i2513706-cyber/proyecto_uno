import json
import openpyxl
from pathlib import Path
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)
PRODUCTO = "kombucha caf\u00e9"

def reset_stock():
    wb = openpyxl.load_workbook(Path("inventario.xlsx"))
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=False):
        if row[1].value == PRODUCTO:
            row[2].value = 60
            break
    wb.save("inventario.xlsx")
    wb.close()

reset_stock()

tests = [
    ("stock_suficiente", {"producto": PRODUCTO, "cantidad": 5}, 200, {"estado": "picking_generado", "producto": PRODUCTO, "stock_pedido": 5, "ubicacion": "A-01"}),
    ("stock_insuficiente", {"producto": PRODUCTO, "cantidad": 999}, 200, {"estado": "sin_stock", "stock_disponible": 55}),
    ("producto_inexistente", {"producto": "producto falso", "cantidad": 1}, 404, {"error": "Producto no encontrado en inventario"}),
    ("cantidad_invalida", {"producto": PRODUCTO, "cantidad": -1}, 422, None),
]

passed = 0
failed = 0

for name, body, exp_status, exp_body in tests:
    resp = client.post("/picking/validar", json=body)
    if resp.status_code != exp_status:
        print(f"FAIL {name}: status esperado {exp_status}, recibido {resp.status_code}")
        failed += 1
    elif exp_body and all(resp.json().get(k) == v for k, v in exp_body.items()):
        print(f"PASS {name}: {json.dumps(resp.json(), ensure_ascii=False)}")
        passed += 1
    elif exp_body is None:
        print(f"PASS {name}: status {resp.status_code}")
        passed += 1
    else:
        print(f"FAIL {name}: body mismatch, esperado {exp_body}, recibido {resp.json()}")
        failed += 1

# Check stock was reduced
wb = openpyxl.load_workbook(Path("inventario.xlsx"))
ws = wb.active
for row in ws.iter_rows(min_row=2, values_only=False):
    if row[1].value == PRODUCTO:
        stock = row[2].value
        break
wb.close()
print(f"\nStock restante de '{PRODUCTO}': {stock} (esperado 55)")

reset_stock()

print(f"\nPasaron: {passed}/{passed+failed}")
print(f"Fallaron: {failed}/{passed+failed}")
