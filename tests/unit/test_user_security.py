from app.models.user import User
from app.schemas.base import UserCreate
from app.schemas.user import UserRead

from pydantic import ValidationError
import pytest

from uuid import uuid4
from datetime import datetime

# ================================================
# Verifying Right and Wrong Passwords
# ================================================

def test_verify_password_correct():
    hashed = User.hash_password("TestPass123")
    user = User(password_hash=hashed)
    assert user.verify_password("TestPass123") is True

def test_verify_password_wrong():
    hashed = User.hash_password("TestPass123")
    user = User(password_hash=hashed)
    assert user.verify_password("WrongPass123") is False

# ================================================
# Verifying Hash Is Not Stored As Plain Text
# ================================================

def test_hash_is_not_plain_text():
    hashed = User.hash_password("TestPass123")
    assert hashed != "TestPass123"

# ================================================
# Verifying Same Password Gives Different Hashes
# ================================================

def test_same_password_gives_different_hashes():
    first_hash = User.hash_password("TestPass123")
    second_hash = User.hash_password("TestPass123")
    assert first_hash != second_hash

    user_one = User(password_hash=first_hash)
    user_two = User(password_hash=second_hash)
    assert user_one.verify_password("TestPass123") is True

def test_user_read_omits_password_hash():
    user_read = UserRead(
        id=uuid4(),
        username="testuser",
        email="test@example.com",
        first_name="Test",
        last_name="User",
        is_active=True,
        is_verified=False,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    data = user_read.model_dump()
    assert "password_hash" not in data

def test_user_create_rejects_invalid_email():
    with pytest.raises(ValidationError):
        UserCreate(
            first_name="Test",
            last_name="User",
            email="not-an-email",
            username="testuser",
            password="SecurePass123",
        )

def test_user_create_rejects_short_password():
    with pytest.raises(ValidationError):
        UserCreate(
            first_name="Test",
            last_name="User",
            email="test@example.com",
            username="testuser",
            password="d0ggy", 
        )