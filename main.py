from fastapi import FastAPI, HTTPException, status, Depends, Request
from database import engine, Base, SessionLocal
from schemas import ParkingSlotCreate, StandardResponse, ParkingSlotSchema
from sqlalchemy.orm import Session
from datetime import datetime, timezone
import UserService 

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/parking-slots", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def add_parking_slot(slot: ParkingSlotCreate, request: Request, db: Session = Depends(get_db)):
    result = UserService.create_parking_slot(slot, db)
    
    if result == "DUPLICATE_CODE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vị trí đỗ này đã tồn tại trên hệ thống, không thể tạo trùng"
        )
        
    return StandardResponse(
        statusCode=201,
        message="Thêm vị trí đỗ xe thành công",
        error=None,
        data=ParkingSlotSchema.model_validate(result),
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()+"Z"
    )

@app.get("/parking-slots", response_model=StandardResponse, status_code=status.HTTP_200_OK)
def get_all_parking_slots(request: Request, db: Session = Depends(get_db)):
    slots = UserService.get_all_slots(db)
    
    data_list = [ParkingSlotSchema.model_validate(s) for s in slots]
    
    return StandardResponse(
        statusCode=200,
        message="Lấy danh sách vị trí đỗ xe thành công",
        error=None,
        data=data_list,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()+"Z"
    )

@app.get("/parking-slots/{slot_id}", response_model=StandardResponse, status_code=status.HTTP_200_OK)
def get_parking_slot_detail(slot_id: int, request: Request, db: Session = Depends(get_db)):
    slot = UserService.get_slot_by_id(slot_id, db)

    if slot is None:
        error_response = StandardResponse(
            statusCode=404,
            message="Parking slot not found",
            error="Not Found",
            data=None,
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()+"Z"
        )
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=error_response.model_dump() 
        )
        
    return StandardResponse(
        statusCode=200,
        message="Lấy chi tiết vị trí đỗ xe thành công",
        error=None,
        data=ParkingSlotSchema.model_validate(slot),
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()+"Z"
    )
