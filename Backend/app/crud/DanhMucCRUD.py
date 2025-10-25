from sqlalchemy.orm import Session
from app.models import DanhMuc

# ---------------------------
# DanhMuc
def createDanhMuc(db: Session, tenDanhMuc: str):
    dm = DanhMuc.DanhMuc(tenDanhMuc=tenDanhMuc)
    db.add(dm)
    db.commit()
    db.refresh(dm)
    return dm

def getDanhMuc(db: Session, maDanhMuc: int):
    return db.query(DanhMuc.DanhMuc).filter(DanhMuc.DanhMuc.maDanhMuc == maDanhMuc).first()

def listDanhMuc(db: Session, skip: int = 0, limit: int = 100):
    return db.query(DanhMuc.DanhMuc).offset(skip).limit(limit).all()

def updateDanhMuc(db: Session, maDanhMuc: int, tenDanhMuc: str):
    dm = getDanhMuc(db, maDanhMuc)
    if not dm:
        return None
    dm.tenDanhMuc = tenDanhMuc
    db.commit()
    db.refresh(dm)
    return dm

def deleteDanhMuc(db: Session, maDanhMuc: int):
    dm = getDanhMuc(db, maDanhMuc)
    if not dm:
        return None
    db.delete(dm)
    db.commit()
    return dm
