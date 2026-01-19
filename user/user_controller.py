from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .model import User
from .schema import Create_user, Update_user
from database import SessionLocal

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/createuser", response_model=Create_user)
def create_user(user: Create_user, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email déjà utilisé")

    new_user = User(
        name=user.name,
        email=user.email,
        password=user.password,
        role=user.role,
        is_active=user.is_active,
        last_login=user.last_login
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/getuser", response_model=list[Create_user])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.get("/getuserbyid/{user_id}", response_model=Create_user)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User non trouvé")
    return user


@router.patch("/patchuser/{user_id}", response_model=Create_user)
def update_user(user_id: int, user_update: Update_user, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User non trouvé")

    for key, value in user_update.dict(exclude_unset=True).items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user
@router.put("/putuser/{user_id}", response_model=Create_user)
def update_user(user_id: int, user_update: Create_user, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User non trouvé")

    user.name = user_update.name
    user.email = user_update.email
    user.password = user_update.password
    user.role = user_update.role
    user.is_active = user_update.is_active
    user.last_login = user_update.last_login

    db.commit()
    db.refresh(user)
    return user



@router.delete("/supp/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User non trouvé")

    db.delete(user)
    db.commit()
    return {"message": "User supprimé avec succès"}
