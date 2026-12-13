from fastapi import APIRouter, Depends, HTTPException, status
from mysql.connector import IntegrityError

from app.models.user import UserRegister, UserResponse
from app.database.user_operations import create_user, get_user_by_email
from app.core.security import hash_password

from fastapi.security import OAuth2PasswordRequestForm

from app.database.user_operations import get_user_by_email
from app.core.security import verify_password, create_access_token

from app.core.dependencies import get_current_user

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(user: UserRegister):

    # Check whether the email is already registered.
    existing_user = get_user_by_email(str(user.email))

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email is already registered.",
        )

    # Hash the password before saving it.
    hashed_password = hash_password(user.password)

    try:
        user_id = create_user(
            full_name=user.full_name,
            email=str(user.email),
            password_hash=hashed_password,
            role="athlete",
        )

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Email is already registered.",
        )

    return {
        "id": user_id,
        "full_name": user.full_name,
        "email": str(user.email),
        "role": "athlete",
    }



@router.post("/login")
def login_user(form_data: OAuth2PasswordRequestForm = Depends()):

    # Find the user by email.
    user = get_user_by_email(form_data.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Verify the submitted password.
    if not verify_password(
        form_data.password,
        user["password_hash"],
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create a JWT access token.
    access_token = create_access_token(
        user_id=user["id"],
        role=user["role"],
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

@router.get("/me", response_model=UserResponse)
def read_current_user(
    current_user: dict = Depends(get_current_user),
):
    return current_user