create database QLBH
use QLBH

CREATE TABLE DanhMuc (
    maDanhMuc INTEGER PRIMARY KEY AUTOINCREMENT, -- Mã tự động tăng
    tenDanhMuc TEXT NOT NULL                    -- Tên danh mục
);

CREATE TABLE DanhMucCon (
    maDanhMucCon INTEGER PRIMARY KEY AUTOINCREMENT,
    tenDanhMucCon TEXT NOT NULL,
    maDanhMuc INTEGER NOT NULL,
    FOREIGN KEY (maDanhMuc) REFERENCES DanhMuc(maDanhMuc)
);


CREATE TABLE LoaiSanPham (
    maLoaiSP INTEGER PRIMARY KEY AUTOINCREMENT,
    tenLoaiSP TEXT NOT NULL,
    maDanhMucCon INTEGER NOT NULL,
    FOREIGN KEY (maDanhMucCon) REFERENCES DanhMucCon(maDanhMucCon)
);

CREATE TABLE SanPham (
    maSP INTEGER PRIMARY KEY AUTOINCREMENT,
    tenSP TEXT NOT NULL,
    gia REAL NOT NULL,
    soLuongTon INTEGER NOT NULL DEFAULT 0,
    maLoaiSP INTEGER NOT NULL,
    FOREIGN KEY (maLoaiSP) REFERENCES LoaiSanPham(maLoaiSP)
);
