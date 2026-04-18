from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from erp_backend.app.database import SessionLocal
from erp_backend.app.models.supplier import Supplier

router = APIRouter()

# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create supplier
@router.post("/suppliers/")
def create_supplier(
    client: str,
    purchasing_group: str,
    description: str,
    phone: str,
    fax: str,
    extension: str,
    email: str,
    db: Session = Depends(get_db)
):
    supplier = Supplier(
        client=client,
        purchasing_group=purchasing_group,
        description=description,
        phone=phone,
        fax=fax,
        extension=extension,
        email=email
    )

@router.get("/suppliers/")
def get_suppliers(db: Session = Depends(get_db)):
    suppliers = db.query(Supplier).all()
    return suppliers

    db.add(supplier)
    db.commit()
    db.refresh(supplier)

    return supplier