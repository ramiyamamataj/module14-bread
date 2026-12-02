import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Session, relationship
from app.database import Base
from app.security import hash_password, verify_password


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    calculations = relationship(
        "Calculation",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    def check_password(self, plain_password: str) -> bool:
        return verify_password(plain_password, self.password_hash)

    @classmethod
    def register(cls, db: Session, user_data):
        existing_user = (
            db.query(cls)
            .filter(
                (cls.username == user_data.username)
                | (cls.email == user_data.email)
            )
            .first()
        )
        if existing_user:
            raise ValueError("Username or email already registered")

        new_user = cls(
            username=user_data.username,
            email=user_data.email,
            password_hash=hash_password(user_data.password),
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    @classmethod
    def authenticate(cls, db: Session, username: str, password: str):
        user = db.query(cls).filter(cls.username == username).first()
        if not user or not user.check_password(password):
            return None
        return user
