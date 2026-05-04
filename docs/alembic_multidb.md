# Alembic Multi-Database Setup

This repository now has two migration tracks:

- `alembic_common/` for the shared common database
- `alembic_tenant/` for tenant-specific databases

Model grouping is explicit in `migration_config/model_groups.py`:

```python
tenant_models = [Invoice]
common_models = [User]
```

Typical commands:

```powershell
alembic -c alembic_common.ini revision --autogenerate -m "common change"
alembic -c alembic_common.ini upgrade head
alembic -c alembic_tenant.ini -x tenant=tenant1 revision --autogenerate -m "tenant change"
alembic -c alembic_tenant.ini -x tenant=tenant1 upgrade head
```

If there is only one tenant in `DATABASE_CONFIG`, the tenant environment can infer it automatically. Otherwise pass `-x tenant=<tenant_id>`.
