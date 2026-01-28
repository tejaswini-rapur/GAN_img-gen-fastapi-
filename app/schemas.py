from pydantic import BaseModel

class GeneraterRequest(BaseModel):
    seed: int
    truncation: float = 0.7