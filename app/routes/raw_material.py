from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from erp_backend.app.database import SessionLocal
from erp_backend.app.models.raw_material import RawMaterial
from erp_backend.app.models.stock_movement import StockMovement
from erp_backend.app.models.bom import BOM
from erp_backend.app.models.product import Product

router = APIRouter()

# 🔹 DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =========================================================
# ✅ CREATE RAW MATERIAL
# =========================================================
@router.post("/materials/")
def create_material(name: str, unit: str, stock: int, db: Session = Depends(get_db)):
    material = RawMaterial(
        name=name,
        unit=unit,
        current_stock=stock
    )
    db.add(material)
    db.commit()
    db.refresh(material)
    return material

# =========================================================
# ✅ GET ALL MATERIALS
# =========================================================
@router.get("/materials/")
def get_materials(db: Session = Depends(get_db)):
    return db.query(RawMaterial).all()

# =========================================================
# ✅ STOCK MOVEMENT (IN / OUT)
# =========================================================
@router.post("/materials/move/")
def move_stock(material_id: int, movement_type: str, quantity: int, db: Session = Depends(get_db)):

    material = db.query(RawMaterial).filter(RawMaterial.id == material_id).first()

    if not material:
        return {"error": "Material not found"}

    if movement_type == "IN":
        material.current_stock += quantity
    elif movement_type == "OUT":
        if material.current_stock < quantity:
            return {"error": "Not enough stock"}
        material.current_stock -= quantity
    else:
        return {"error": "Invalid movement type"}

    # log movement
    movement = StockMovement(
        material_id=material_id,
        movement_type=movement_type,
        quantity=quantity
    )

    db.add(movement)
    db.commit()

    return {"message": "Stock updated successfully"}

# =========================================================
# ✅ PRODUCTION USING BOM (SMART ERP LOGIC)
# =========================================================
@router.post("/produce/")
def produce(product_id: int, quantity: int, db: Session = Depends(get_db)):

    # 🔍 get product
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return {"error": "Product not found"}

    # 🔍 get BOM
    bom_items = db.query(BOM).filter(BOM.product_id == product_id).all()
    if not bom_items:
        return {"error": "No BOM defined"}

    # 🔍 check stock
    for item in bom_items:
        material = db.query(RawMaterial).filter(RawMaterial.id == item.material_id).first()
        required = item.quantity_required * quantity

        if material.current_stock < required:
            return {"error": f"Not enough stock for material {material.name}"}

    # ✅ deduct materials
    for item in bom_items:
        material = db.query(RawMaterial).filter(RawMaterial.id == item.material_id).first()
        required = item.quantity_required * quantity

        material.current_stock -= required

        movement = StockMovement(
            material_id=material.id,
            movement_type="OUT",
            quantity=required
        )
        db.add(movement)

    # ✅ INCREASE PRODUCT STOCK 🔥
    product.current_stock += quantity
    print("STOCK:", material.current_stock, "REQUIRED:", required)

    db.commit()

    return {"message": "Production completed & product stock updated"}