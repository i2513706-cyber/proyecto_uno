from fastapi import FastAPI

from app.routers.picking import router as picking_router

app = FastAPI()
app.include_router(picking_router)


@app.get("/")
def saludar():
    return {"mensaje": "bienvenidos"}
