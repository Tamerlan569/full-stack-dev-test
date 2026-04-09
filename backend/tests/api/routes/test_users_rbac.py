from app import crud
from app.core.config import settings
from app.models import UserCreate, UserRole
from sqlmodel import Session

from tests.utils.utils import random_email, random_lower_string


def get_token_headers(client, email: str, password: str) -> dict[str, str]:
    response = client.post(
        f"{settings.API_V1_STR}/login/access-token",
        data={"username": email, "password": password},
    )
    assert response.status_code == 200
    access_token = response.json()["access_token"]
    return {"Authorization": f"Bearer {access_token}"}


def test_manager_can_list_users_and_view_metrics_but_not_create_user(
    client, db: Session
) -> None:
    email = random_email()
    password = random_lower_string()
    crud.create_user(
        session=db,
        user_create=UserCreate(
            email=email,
            password=password,
            role=UserRole.MANAGER,
            is_active=True,
        ),
    )

    headers = get_token_headers(client, email, password)

    list_response = client.get(f"{settings.API_V1_STR}/users/", headers=headers)
    assert list_response.status_code == 200

    metrics_response = client.get(f"{settings.API_V1_STR}/metrics/", headers=headers)
    assert metrics_response.status_code == 200
    assert metrics_response.json()["user_count"] >= 1

    create_response = client.post(
        f"{settings.API_V1_STR}/users/",
        headers=headers,
        json={
            "email": random_email(),
            "password": "password123",
            "full_name": "New User",
            "role": "member",
            "is_active": True,
        },
    )
    assert create_response.status_code == 403


def test_member_cannot_access_user_list_or_metrics(client, db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    crud.create_user(
        session=db,
        user_create=UserCreate(
            email=email,
            password=password,
            role=UserRole.MEMBER,
            is_active=True,
        ),
    )

    headers = get_token_headers(client, email, password)

    response = client.get(f"{settings.API_V1_STR}/users/", headers=headers)
    assert response.status_code == 403

    metrics_response = client.get(f"{settings.API_V1_STR}/metrics/", headers=headers)
    assert metrics_response.status_code == 403


def test_admin_can_create_user_and_view_metrics(
    client, superuser_token_headers: dict[str, str]
) -> None:
    metrics_response = client.get(
        f"{settings.API_V1_STR}/metrics/", headers=superuser_token_headers
    )
    assert metrics_response.status_code == 200
    metrics = metrics_response.json()
    assert metrics["user_count"] >= 1
    assert metrics["item_count"] >= 0

    user_email = random_email()
    create_response = client.post(
        f"{settings.API_V1_STR}/users/",
        headers=superuser_token_headers,
        json={
            "email": user_email,
            "password": "password123",
            "full_name": "Created Manager",
            "role": "manager",
            "is_active": True,
        },
    )
    assert create_response.status_code == 200
    created_user = create_response.json()
    assert created_user["email"] == user_email
    assert created_user["role"] == "manager"
