from sqlalchemy.orm import Session, with_polymorphic
from app.models.KhuyenMai import (
    KhuyenMai,
    KhuyenMaiGiamGiaSP,
    KhuyenMaiTangSP,
    KhuyenMaiGiamGiaDH,
)


# ----------------------
# CREATE
def createGiamGiaSP(db: Session, maSanPham: str, soLuongMuaToiThieu: int, soTienGiam: float, moTa: str = None):
    km = KhuyenMaiGiamGiaSP(
        loaiKM="giamGiaSP",
        maSanPham=maSanPham,
        soLuongMuaToiThieu=soLuongMuaToiThieu,
        soTienGiam=soTienGiam,
        moTa=moTa,
    )
    db.add(km)
    db.commit()
    db.refresh(km)
    return km


def createTangSP(db: Session, maSanPham: str, soLuongMuaToiThieu: int, maSanPhamTang: str, soLuongTang: int, moTa: str = None):
    km = KhuyenMaiTangSP(
        loaiKM="tangSP",
        maSanPham=maSanPham,
        soLuongMuaToiThieu=soLuongMuaToiThieu,
        maSanPhamTang=maSanPhamTang,
        soLuongTang=soLuongTang,
        moTa=moTa,
    )
    db.add(km)
    db.commit()
    db.refresh(km)
    return km


def createGiamGiaDH(db: Session, maDonHang: str, soTienToiThieu: float, soTienGiam: float, moTa: str = None):
    km = KhuyenMaiGiamGiaDH(
        loaiKM="giamGiaDH",
        maDonHang=maDonHang,
        soTienToiThieu=soTienToiThieu,
        soTienGiam=soTienGiam,
        moTa=moTa,
    )
    db.add(km)
    db.commit()
    db.refresh(km)
    return km


# ----------------------
# READ
def getKhuyenMai(db: Session, maKhuyenMai: int):
    km_poly = with_polymorphic(KhuyenMai, "*")
    return db.query(km_poly).filter(km_poly.maKhuyenMai == maKhuyenMai).first()


def listKhuyenMai(db: Session, skip: int = 0, limit: int = 100):
    km_poly = with_polymorphic(KhuyenMai, "*")
    return db.query(km_poly).offset(skip).limit(limit).all()


# ----------------------
# UPDATE
def updateKhuyenMai(db: Session, maKhuyenMai: int, updates: dict):
    km = db.query(KhuyenMai).filter(KhuyenMai.maKhuyenMai == maKhuyenMai).first()
    if not km:
        return None
    for key, value in updates.items():
        if hasattr(km, key):
            setattr(km, key, value)
    db.commit()
    db.refresh(km)
    return km


# ----------------------
# DELETE
def deleteKhuyenMai(db: Session, maKhuyenMai: int):
    km = db.query(KhuyenMai).filter(KhuyenMai.maKhuyenMai == maKhuyenMai).first()
    if not km:
        return None
    db.delete(km)
    db.commit()
    return km
