from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String, nullable=False)
    company_name = Column(String, nullable=False)
    city = Column(String)
    contact_person = Column(String)
    phone = Column(String)
    email = Column(String)

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    invoice_number = Column(String, nullable=False)
    invoice_amount = Column(Float)
    invoice_date = Column(Date)
    due_date = Column(Date)
    status = Column(String, default="New")
    last_follow_up_notes = Column(String)
