from sqlalchemy import Column, Integer, String
from erp_backend.app.database import Base

class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    client = Column(String)
    purchasing_group = Column(String)
    description = Column(String)
    phone = Column(String)
    fax = Column(String)
    extension = Column(String)
    email = Column(String)