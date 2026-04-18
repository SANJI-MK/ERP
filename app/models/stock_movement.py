from sqlalchemy import Column, Integer, String, ForeignKey
from erp_backend.app.database import Base

class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("raw_materials.id"))
    movement_type = Column(String)  # IN / OUT
    quantity = Column(Integer)