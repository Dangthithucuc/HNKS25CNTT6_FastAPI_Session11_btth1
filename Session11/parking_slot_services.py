from sqlalchemy.orm import Session
from models import ParkingSlotModel
from schemas import CreateParkingSlot

def get_all_parking_slots_service(db: Session):
    parking_slots = db.query(ParkingSlotModel).all()
    return parking_slots

def get_parking_slot_by_id_service(slot_id: int, db: Session):
    parking_slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    return parking_slot

def create_parking_slot_service(new_slot: CreateParkingSlot, db: Session):
    parking_slot = ParkingSlotModel(**new_slot.model_dump())
    try:
        db.add(parking_slot)
        db.commit()
        db.refresh(parking_slot)
        return parking_slot

    except Exception:
        db.rollback()
        raise
