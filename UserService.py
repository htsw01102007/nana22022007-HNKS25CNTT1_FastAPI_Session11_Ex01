from models import ParkingSlotModel
from schemas import ParkingSlotCreate
from sqlalchemy.orm import Session

def get_all_slots(db: Session):
    return db.query(ParkingSlotModel).all()

def get_slot_by_id(slot_id: int, db: Session):
    return db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()

def create_parking_slot(slot_data: ParkingSlotCreate, db: Session):
    exist_slot = db.query(ParkingSlotModel).filter(
        ParkingSlotModel.slot_code == slot_data.slot_code
    ).first()
    
    if exist_slot:
        return "DUPLICATE_CODE"

    new_slot = ParkingSlotModel(
        slot_code=slot_data.slot_code,
        zone_name=slot_data.zone_name,
        max_weight=slot_data.max_weight
    )
    
    try:
        db.add(new_slot)
        db.commit()           
        db.refresh(new_slot)  
        return new_slot
    except Exception as e:
        db.rollback()          
        raise e