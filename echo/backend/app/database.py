import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# 1) نحمّل متغيرات ملف .env
load_dotenv()

# 2) نقرأ رابط الاتصال
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL غير موجود في ملف .env")

# 3) المحرك (Engine): هو من يتصل فعلياً بـ PostgreSQL
engine = create_engine(DATABASE_URL)

# 4) الجلسة (Session): تُستخدم لاحقاً لتنفيذ الاستعلامات
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 5) الأساس (Base): ستورث منه نماذج الجداول لاحقاً
Base = declarative_base()


# اختبار سريع عند تشغيل هذا الملف مباشرة
if __name__ == "__main__":
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_database();")).scalar()
        print("Connected to database:", result)