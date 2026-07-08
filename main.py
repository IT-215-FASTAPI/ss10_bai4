from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/shipments/{shipment_id}")
def check_shipment_status(shipment_id: int, db: Session = Depends(get_db)):
    shipment_record = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    
    if not shipment_record:
        raise HTTPException(
            status_code=404, 
            detail=f"Không tìm thấy mã vận đơn với ID: {shipment_id}"
        )
        
    return {
        "message": "Tra cứu vận đơn thành công",
        "data": {
            "id": shipment_record.id,
            "status": shipment_record.status
        }
    }