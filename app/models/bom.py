from sqlalchemy import Column, Integer, ForeignKey
from erp_backend.app.database import Base

class BOM(Base):
    __tablename__ = "bom"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    material_id = Column(Integer, ForeignKey("raw_materials.id"))
    quantity_required = Column(Integer)