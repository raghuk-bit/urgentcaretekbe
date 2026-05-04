from sqlalchemy import MetaData
from sqlalchemy.sql.schema import Table

from migration_config.model_groups import common_models, tenant_models


def build_metadata(models: list[type]) -> MetaData:
    metadata = MetaData()
    for model in models:
        table: Table = model.__table__
        table.to_metadata(metadata)
    return metadata


common_metadata = build_metadata(common_models)
tenant_metadata = build_metadata(tenant_models)
