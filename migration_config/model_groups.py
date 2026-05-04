from app.models.common import TenantMaster
from app.models.invoice import Invoice
from app.models.user import User


tenant_models = [Invoice]
common_models = [User, TenantMaster]
