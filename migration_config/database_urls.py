import asyncio
import json

from app.core.config import get_settings


settings = get_settings()


def get_database_config_from_settings() -> dict[str, str]:
    return settings.DATABASE_CONFIG


async def get_database_config_from_aws() -> dict[str, str]:
    import aioboto3

    async with aioboto3.Session().client(
        "secretsmanager",
        region_name=settings.AWS_REGION,
    ) as client:
        response = await client.get_secret_value(SecretId=settings.SECRET_NAME)

    return json.loads(response["SecretString"])


async def load_database_config_uncached() -> dict[str, str]:
    if settings.DB_CRED_SOURCE.upper() == "AWS_SECRET_MANAGER":
        return await get_database_config_from_aws()
    return get_database_config_from_settings()


def load_database_config_uncached_sync() -> dict[str, str]:
    return asyncio.run(load_database_config_uncached())


def get_common_database_url_sync() -> str:
    database_config = load_database_config_uncached_sync()
    db_url = database_config.get("common_db")
    if not db_url:
        raise RuntimeError("DATABASE_CONFIG is missing 'common_db'")
    return db_url


def get_tenant_database_urls_sync() -> dict[str, str]:
    database_config = load_database_config_uncached_sync()
    return {
        tenant_id: db_url
        for tenant_id, db_url in database_config.items()
        if tenant_id != "common_db"
    }


def get_tenant_database_url_sync(
    tenant_id: str | None = None,
    db_url: str | None = None,
) -> str:
    if db_url:
        return db_url

    tenant_urls = get_tenant_database_urls_sync()
    if tenant_id:
        try:
            return tenant_urls[tenant_id]
        except KeyError as exc:
            raise RuntimeError(f"Unknown tenant '{tenant_id}'") from exc

    if len(tenant_urls) == 1:
        return next(iter(tenant_urls.values()))

    available_tenants = ", ".join(sorted(tenant_urls))
    raise RuntimeError(
        "Tenant migration requires a tenant selection. "
        f"Use -x tenant=<tenant_id>. Available tenants: {available_tenants}"
    )
