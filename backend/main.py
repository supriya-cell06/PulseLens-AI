from pathlib import Path
from typing import List
from fastapi import FastAPI, Depends, HTTPException, Header, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from .database import engine, get_db, Base, SessionLocal
from . import models, schemas, auth

Base.metadata.create_all(bind=engine)


def seed_demo_user():
    db = SessionLocal()
    try:
        demo_email = "demo@pulselens.ai"
        existing = db.query(models.User).filter(models.User.email == demo_email).first()
        if not existing:
            demo_user = models.User(
                full_name="Demo Reviewer",
                email=demo_email,
                password_hash=auth.hash_password("demo1234"),
            )
            db.add(demo_user)
            db.commit()
    finally:
        db.close()


seed_demo_user()

app = FastAPI(
    title="PulseLens AI — Precision Pro Cross-Platform Vitals Platform",
    description="Zero-Hardware Browser rPPG (MediaPipe Face Mesh + POS + 100Hz + SNR SQI + Rolling Median) with Auth, FastAPI & SQLite",
    version="6.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "version": "6.0.0",
        "engine": "MediaPipe-FaceMesh + POS + 100Hz + SNR-SQI + MedianFilter",
        "auth": "enabled",
        "privacy": "100% client-side video processing",
        "database": "sqlite",
    }


@app.post("/api/auth/register", response_model=schemas.AuthResponse, status_code=status.HTTP_201_CREATED)
def register(payload: schemas.UserRegister, db: Session = Depends(get_db)):
    email_clean = payload.email.strip().lower()
    if "@" not in email_clean or "." not in email_clean:
        raise HTTPException(status_code=400, detail="Please enter a valid email address.")

    existing = db.query(models.User).filter(models.User.email == email_clean).first()
    if existing:
        raise HTTPException(status_code=400, detail="An account with this email already exists.")

    user = models.User(
        full_name=payload.full_name.strip(),
        email=email_clean,
        password_hash=auth.hash_password(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = auth.create_session_token(db, user.id)
    return {"access_token": token, "token_type": "bearer", "user": user}


@app.post("/api/auth/login", response_model=schemas.AuthResponse)
def login(payload: schemas.UserLogin, db: Session = Depends(get_db)):
    email_clean = payload.email.strip().lower()
    user = db.query(models.User).filter(models.User.email == email_clean).first()
    if not user or not auth.verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    token = auth.create_session_token(db, user.id)
    return {"access_token": token, "token_type": "bearer", "user": user}


@app.get("/api/auth/me", response_model=schemas.UserPublic)
def get_me(current_user: models.User = Depends(auth.get_current_user)):
    return current_user


@app.post("/api/auth/logout")
def logout(authorization: str = Header(default=None), db: Session = Depends(get_db)):
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ", 1)[1].strip()
        db.query(models.UserSession).filter(models.UserSession.token == token).delete()
        db.commit()
    return {"logged_out": True}


@app.post("/api/scans", response_model=schemas.VitalScanResponse)
def create_scan(
    scan: schemas.VitalScanCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    db_scan = models.VitalScan(**scan.model_dump(), user_id=current_user.id)
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    return db_scan


@app.get("/api/scans", response_model=List[schemas.VitalScanResponse])
def list_scans(
    limit: int = 25,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    return (
        db.query(models.VitalScan)
        .filter(models.VitalScan.user_id == current_user.id)
        .order_by(models.VitalScan.created_at.desc())
        .limit(limit)
        .all()
    )


@app.delete("/api/scans/{scan_id}")
def delete_scan(
    scan_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    record = (
        db.query(models.VitalScan)
        .filter(models.VitalScan.id == scan_id, models.VitalScan.user_id == current_user.id)
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Scan record not found")
    db.delete(record)
    db.commit()
    return {"deleted": True, "id": scan_id}


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
app.mount("/css", StaticFiles(directory=str(FRONTEND_DIR / "css")), name="css")
app.mount("/js", StaticFiles(directory=str(FRONTEND_DIR / "js")), name="js")


@app.get("/auth")
def serve_auth():
    return FileResponse(str(FRONTEND_DIR / "auth.html"))


@app.get("/")
def serve_index():
    return FileResponse(str(FRONTEND_DIR / "index.html"))
