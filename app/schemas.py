from pydantic import BaseModel, Field


class PickingRequest(BaseModel):
    producto: str
    cantidad: int = Field(gt=0)
