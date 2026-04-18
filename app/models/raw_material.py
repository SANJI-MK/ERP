from sqlalchemy import Column,Integer,String
from erp_backend.app.database import Base

class RawMaterial(Base):
    __tablename__ = "raw_materials"

    id = Column(Integer,primary_key = True,index=True)
    name = Column(String,nullable=False)
    unit = Column(String)
    current_stock = Column(Integer,default= 0) 