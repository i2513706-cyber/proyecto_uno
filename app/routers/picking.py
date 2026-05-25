from fastapi import APIRouter, Response

from app.inventario import validar_stock
from app.schemas import PickingRequest

router = APIRouter()


@router.post("/picking/validar")
def validar_picking(req: PickingRequest, response: Response):
    data, status_code = validar_stock(req.producto, req.cantidad)
    response.status_code = status_code
    return data
