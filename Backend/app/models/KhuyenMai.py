from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database import Base

class KhuyenMai(Base):
    __tablename__ = "khuyenmai"

    maKhuyenMai = Column(Integer, primary_key=True, index=True)
    loaiKM = Column(String, nullable=False)  # phân biệt loại khuyến mãi
    moTa = Column(String, nullable=True)

    __mapper_args__ = {
        "polymorphic_identity": "khuyenmai",
        "polymorphic_on": loaiKM,
        "with_polymorphic": "*"
    }

# ---------------------------
# Loại 1: Khuyến mãi giảm giá sản phẩm
class KhuyenMaiGiamGiaSP(KhuyenMai):
    __tablename__ = "khuyenmai_giamgiasp"

    maKhuyenMai = Column(Integer, ForeignKey("khuyenmai.maKhuyenMai"), primary_key=True)
    maSanPham = Column(String, nullable=False)
    soLuongMuaToiThieu = Column(Integer, nullable=False)
    soTienGiam = Column(Float, nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "giamGiaSP",
    }

# ---------------------------
# Loại 2: Tặng thêm sản phẩm
class KhuyenMaiTangSP(KhuyenMai):
    __tablename__ = "khuyenmai_tangsp"

    maKhuyenMai = Column(Integer, ForeignKey("khuyenmai.maKhuyenMai"), primary_key=True)
    maSanPham = Column(String, nullable=False)
    soLuongMuaToiThieu = Column(Integer, nullable=False)
    maSanPhamTang = Column(String, nullable=False)
    soLuongTang = Column(Integer, nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "tangSP",
    }

# ---------------------------
# Loại 3: Giảm giá theo đơn hàng
class KhuyenMaiGiamGiaDH(KhuyenMai):
    __tablename__ = "khuyenmai_giamgiadh"

    maKhuyenMai = Column(Integer, ForeignKey("khuyenmai.maKhuyenMai"), primary_key=True)
    maDonHang = Column(String, nullable=False)
    soTienToiThieu = Column(Float, nullable=False)
    soTienGiam = Column(Float, nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "giamGiaDH",
    }
