from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate


class UserService:

    @staticmethod
    def create_user(db: Session, user: UserCreate):
        db_user = User(
            email=user.email,
            password_hash=user.password,  # Replace with hashed password later
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        return db_user

    @staticmethod
    def get_user_by_email(db: Session, email: str):
        return db.query(User).filter(User.email == email).first()