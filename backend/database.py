from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Set DATABASE_URL in the environment (Docker Compose builds it from POSTGRES_PASSWORD in .env).
# Without it, the app falls back to a local SQLite file so no credentials live in code.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./fintech_rag.db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class InvoiceRecord(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String, index=True)
    invoice_date = Column(String)
    supplier_name = Column(String)
    total_amount = Column(Float)
    currency = Column(String)
    confidence = Column(Float)
    raw_text = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine)