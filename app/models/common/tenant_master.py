from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlmodel import Field, SQLModel


def utc_now_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class TenantMaster(SQLModel, table=True):
    __tablename__ = "tenant_master"

    id: UUID = Field(
        default_factory=uuid4,
        sa_column=Column(PG_UUID(as_uuid=True), primary_key=True, nullable=False),
    )
    name: str = Field(index=True, unique=True, nullable=False)
    display_name: str = Field(index=True, unique=True, nullable=False)
    header_name: str = Field(index=True, unique=True, nullable=False)
    is_active: bool = Field(default=True, nullable=False)
    message: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    created_by: str | None = Field(default=None, nullable=True)
    updated_at: datetime = Field(
        default_factory=utc_now_naive,
        sa_column=Column(DateTime(), nullable=False),
    )
    updated_by: str | None = Field(default=None, nullable=True)
    created_at: datetime = Field(
        default_factory=utc_now_naive,
        sa_column=Column(DateTime(), nullable=False),
    )
