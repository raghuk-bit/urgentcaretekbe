from __future__ import annotations

import argparse

from alembic import command
from alembic.config import Config

from migration_config.database_urls import get_tenant_database_urls_sync


def build_config(db_url: str) -> Config:
    config = Config("alembic_tenant.ini")
    config.attributes["configure_logger"] = False
    config.cmd_opts = None
    config.set_main_option("sqlalchemy.url", db_url)
    return config


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run tenant migrations for one or all configured tenants.",
    )
    parser.add_argument(
        "revision",
        nargs="?",
        default="head",
        help="Alembic target revision. Defaults to head.",
    )
    parser.add_argument(
        "--tenant",
        help="Optional tenant id. If omitted, all configured tenants are migrated.",
    )
    args = parser.parse_args()

    tenant_urls = get_tenant_database_urls_sync()
    selected = tenant_urls
    if args.tenant:
        selected = {args.tenant: tenant_urls[args.tenant]}

    for tenant_id, db_url in selected.items():
        print(f"Upgrading tenant '{tenant_id}' to {args.revision}")
        config = build_config(db_url)
        command.upgrade(config, args.revision)


if __name__ == "__main__":
    main()
