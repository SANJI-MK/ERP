from fastapi import FastAPI
from erp_backend.app.database import engine,Base
import erp_backend.app.models.raw_material
from erp_backend.app.routes import raw_material
import erp_backend.app.models.supplier
from erp_backend.app.routes import supplier
import erp_backend.app.models.stock_movement
import erp_backend.app.models.product
import erp_backend.app.models.bom
from erp_backend.app.routes import product
from erp_backend.app.routes import bom




app = FastAPI()
app.include_router(raw_material.router)
app.include_router(supplier.router)
app.include_router(product.router)
app.include_router(bom.router)
Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "ERP Backend Running 🚀"}

@app.get("/test-db")
def test_db():
    return {"status": "DB connected"}