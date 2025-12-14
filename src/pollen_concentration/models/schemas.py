from pydantic import BaseModel, Field

class PollenConcentration(BaseModel):
    from_timestamp: int = Field(alias="from")
    to_timestamp: int = Field(alias="to")
    value: float
    
class Pollen(BaseModel):
    polle: str
    location: str
    data: list[PollenConcentration]

class PollenData(BaseModel):
    from_timestamp: int = Field(alias="from")
    to_timestamp: int = Field(alias="to")
    measurements: list[Pollen]