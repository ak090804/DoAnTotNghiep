from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import DanhMucCRUD

router = APIRouter(
    prefix="/danhmuc",
    tags=["DanhMuc"],
)

# Dependency
def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------
# CREATE
@router.post("/")
def createDanhMuc(tenDanhMuc: str, db: Session = Depends(getDb)):
    return DanhMucCRUD.createDanhMuc(db, tenDanhMuc)

# -------------------
# READ
@router.get("/{maDanhMuc}")
def getDanhMuc(maDanhMuc: int, db: Session = Depends(getDb)):
    return DanhMucCRUD.getDanhMuc(db, maDanhMuc)

@router.get("/")
def listDanhMuc(skip: int = 0, limit: int = 100, db: Session = Depends(getDb)):
    return DanhMucCRUD.listDanhMuc(db, skip, limit)

# -------------------
# UPDATE
@router.put("/{maDanhMuc}")
def updateDanhMuc(maDanhMuc: int, tenDanhMuc: str, db: Session = Depends(getDb)):
    return DanhMucCRUD.updateDanhMuc(db, maDanhMuc, tenDanhMuc)

# -------------------
# DELETE
@router.delete("/{maDanhMuc}")
def deleteDanhMuc(maDanhMuc: int, db: Session = Depends(getDb)):
    return DanhMucCRUD.deleteDanhMuc(db, maDanhMuc)
