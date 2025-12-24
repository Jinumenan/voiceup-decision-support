from pydantic import BaseModel

class ComplaintInput(BaseModel):
    category: str
    text: str
    latitude: float
    longitude: float
    expand_text: bool = True