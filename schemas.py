from pydantic import BaseModel, Field
from typing import Any, Optional
from datetime import datetime

class ParkingSlotCreate(BaseModel):
    slot_code: str = Field(..., min_length=1) 
    zone_name: str = Field(..., min_length=3)  
    max_weight: int = Field(..., gt=0)         

class ParkingSlotSchema(BaseModel):
    id: int
    slot_code: str
    zone_name: str
    max_weight: int
    is_available: bool

    model_config = {
        "from_attributes": True
    }

class StandardResponse(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[Any] = None
    path: str
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"))