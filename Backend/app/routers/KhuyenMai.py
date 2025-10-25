from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import KhuyenMaiCRUD

router = APIRouter(
    prefix="/khuyenmai",
    tags=["KhuyenMai"],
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
@router.post("/giamGiaSP")
def createGiamGiaSP(maSanPham: str, soLuongMuaToiThieu: int, soTienGiam: float, moTa: str, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.createGiamGiaSP(db, maSanPham, soLuongMuaToiThieu, soTienGiam, moTa)

@router.post("/tangSP")
def createTangSP(maSanPham: str, soLuongMuaToiThieu: int, maSanPhamTang: str, soLuongTang: int, moTa: str, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.createTangSP(db, maSanPham, soLuongMuaToiThieu, maSanPhamTang, soLuongTang, moTa)

@router.post("/giamGiaDH")
def createGiamGiaDH(maDonHang: str, soTienToiThieu: float, soTienGiam: float, moTa: str, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.createGiamGiaDH(db, maDonHang, soTienToiThieu, soTienGiam, moTa)

# -------------------
# READ
@router.get("/{maKhuyenMai}")
def getKhuyenMai(maKhuyenMai: int, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.getKhuyenMai(db, maKhuyenMai)

@router.get("/")
def listKhuyenMai(skip: int = 0, limit: int = 100, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.listKhuyenMai(db, skip, limit)

# -------------------
# UPDATE
@router.put("/{maKhuyenMai}")
def updateKhuyenMai(maKhuyenMai: int, updates: dict, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.updateKhuyenMai(db, maKhuyenMai, updates)

# -------------------
# DELETE
@router.delete("/{maKhuyenMai}")
def deleteKhuyenMai(maKhuyenMai: int, db: Session = Depends(getDb)):
    return KhuyenMaiCRUD.deleteKhuyenMai(db, maKhuyenMai)
