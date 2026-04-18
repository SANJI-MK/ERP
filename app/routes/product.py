from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from erp_backend.app.database import SessionLocal
from erp_backend.app.models.product import Product

router = APIRouter()

# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Create product
@router.post("/products/")
def create_product(name: str, db: Session = Depends(get_db)):
    product = Product(name=name, current_stock=0)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

# ✅ Get all products
@router.get("/products/")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()