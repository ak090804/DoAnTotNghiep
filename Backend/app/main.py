from fastapi import FastAPI
from app.database import Base, engine
from app.routers import DanhMuc, KhuyenMai

# XÓA toàn bộ bảng trước
Base.metadata.drop_all(bind=engine)

# TẠO lại bảng
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Web Ban Hang API")

# Gắn router
app.include_router(DanhMuc.router)
app.include_router(KhuyenMai.router)
