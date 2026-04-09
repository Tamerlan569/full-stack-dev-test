"""Add user role

Revision ID: b0ce2f1d0c0a
Revises: fe56fa70289e_add_created_at_to_user_and_item
Create Date: 2026-04-08 00:00:00.000000
"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "b0ce2f1d0c0a"
down_revision = "fe56fa70289e_add_created_at_to_user_and_item"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "user",
        sa.Column(
            "role",
            sa.String(length=50),
            nullable=False,
            server_default="member",
        ),
    )


def downgrade():
    op.drop_column("user", "role")
