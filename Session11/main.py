from fastapi import FastAPI, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime
from database import get_db
from parking_slot_services import (create_parking_slot_service, get_all_parking_slots_service, get_parking_slot_by_id_service)
from schemas import CreateParkingSlot

app = FastAPI()

@app.get("/test-connection")
def test_connect(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message": "Success!"
        }
    except Exception as err:
        return {
            "message": str(err)
        }
    
@app.get("/parking-slots")
def get_all_parking_slots(
    request: Request,
    db: Session = Depends(get_db)
):
    parking_slots = get_all_parking_slots_service(db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": parking_slots,
        "path": request.url.path,
        "timestamp": datetime.now()
    }


@app.get("/parking-slots/{slot_id}")
def get_parking_slot_by_id(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    parking_slot = get_parking_slot_by_id_service(slot_id, db)

    if parking_slot is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parking slot not found"
        )

    return {
        "statusCode": 200,
        "message": "Lấy thông tin vị trí đỗ xe thành công",
        "error": None,
        "data": parking_slot,
        "path": request.url.path,
        "timestamp": datetime.now()
    }


@app.post("/parking-slots")
def create_parking_slot(
    new_slot: CreateParkingSlot,
    request: Request,
    db: Session = Depends(get_db)
):

    parking_slot = create_parking_slot_service(new_slot, db)

    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": parking_slot,
        "path": request.url.path,
        "timestamp": datetime.now()
    }
