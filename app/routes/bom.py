from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from erp_backend.app.database import SessionLocal
from erp_backend.app.models.bom import BOM

router = APIRouter()

# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Create BOM
@router.post("/bom/")
def create_bom(product_id: int, material_id: int, quantity: int, db: Session = Depends(get_db)):
    
    bom = BOM(
        product_id=product_id,
        material_id=material_id,
        quantity_required=quantity
    )

    db.add(bom)
    db.commit()

    return {"message": "BOM created successfully"}

# ✅ Get BOM
@router.get("/bom/")
def get_bom(db: Session = Depends(get_db)):
    return db.query(BOM).all()