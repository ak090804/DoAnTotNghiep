from sqlalchemy import Column, Integer, String
from app.database import Base

class DanhMuc(Base):
    __tablename__ = "danhmuc"

    maDanhMuc = Column(Integer, primary_key=True, index=True, autoincrement=True)
    tenDanhMuc = Column(String, nullable=False)
