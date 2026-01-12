from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from datetime import date

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Invoice Recovery Tracker")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------- CLIENT APIs --------

@app.post("/clients")
def create_client(client: dict, db: Session = Depends(get_db)):
    new_client = models.Client(**client)
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    return new_client

@app.get("/clients")
def list_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).all()

# -------- CASE APIs --------

@app.post("/cases")
def create_case(case: dict, db: Session = Depends(get_db)):
    client = db.query(models.Client).filter(
        models.Client.id == case["client_id"]
    ).first()

    if not client:
        raise HTTPException(status_code=400, detail="Invalid client_id")

    new_case = models.Case(**case)
    db.add(new_case)
    db.commit()
    db.refresh(new_case)
    return new_case

@app.get("/cases")
def list_cases(status: str = None, sort: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Case)

    if status:
        query = query.filter(models.Case.status == status)

    if sort == "asc":
        query = query.order_by(models.Case.due_date.asc())
    elif sort == "desc":
        query = query.order_by(models.Case.due_date.desc())

    return query.all()

@app.get("/cases/{case_id}")
def get_case(case_id: int, db: Session = Depends(get_db)):
    case = db.query(models.Case).filter(models.Case.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case

@app.patch("/cases/{case_id}")
def update_case(case_id: int, data: dict, db: Session = Depends(get_db)):
    case = db.query(models.Case).filter(models.Case.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")

    for key, value in data.items():
        setattr(case, key, value)

    db.commit()
    return {"message": "Case updated"}
