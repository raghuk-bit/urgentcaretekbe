"""create common baseline

Revision ID: 20260330_0001
Revises:
Create Date: 2026-03-30 00:00:01
"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260330_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "user",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_user_name"), "user", ["name"], unique=False)

    op.create_table(
        "tenant_master",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("display_name", sa.String(), nullable=False),
        sa.Column("header_name", sa.String(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("message", sa.Text(), nullable=True),
        sa.Column("created_by", sa.String(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.Column("updated_by", sa.String(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_tenant_master_name"), "tenant_master", ["name"], unique=True)
    op.create_index(
        op.f("ix_tenant_master_display_name"),
        "tenant_master",
        ["display_name"],
        unique=True,
    )
    op.create_index(
        op.f("ix_tenant_master_header_name"),
        "tenant_master",
        ["header_name"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_tenant_master_header_name"), table_name="tenant_master")
    op.drop_index(op.f("ix_tenant_master_display_name"), table_name="tenant_master")
    op.drop_index(op.f("ix_tenant_master_name"), table_name="tenant_master")
    op.drop_table("tenant_master")
    op.drop_index(op.f("ix_user_name"), table_name="user")
    op.drop_table("user")
