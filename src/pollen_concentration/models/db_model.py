from pydantic import BaseModel

class PollenDbModel(BaseModel):
    polle: str
    location: str
    from_timestamp: int
    to_timestamp: int
    concentration: float
