from typing import Any

from fastapi import APIRouter, Depends
from sqlmodel import Session, func, select

from app.api.deps import CurrentUser, SessionDep, require_roles
from app.models import Item, MetricsPublic, User, UserRole

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get(
    "/",
    dependencies=[Depends(require_roles(UserRole.ADMIN, UserRole.MANAGER))],
    response_model=MetricsPublic,
)
def read_metrics(session: SessionDep, current_user: CurrentUser) -> Any:
    """Return a small metrics summary for admin and manager roles."""
    user_count = session.exec(select(func.count()).select_from(User)).one()
    active_user_count = session.exec(
        select(func.count()).select_from(User).where(User.is_active)
    ).one()
    item_count = session.exec(select(func.count()).select_from(Item)).one()
    return MetricsPublic(
        user_count=user_count,
        active_user_count=active_user_count,
        item_count=item_count,
    )
