from sqlalchemy import Column, Integer, String
from erp_backend.app.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    current_stock = Column(Integer, default=0)  # 🔥 NEW