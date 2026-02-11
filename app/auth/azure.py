from fastapi_azure_auth import SingleTenantAzureAuthorizationCodeBearer
import os

# This object is like a "Security Guard." It knows exactly what 
# a valid Azure ID card looks like and will reject anything fake.
azure_scheme = SingleTenantAzureAuthorizationCodeBearer(
    app_client_id=os.getenv("AZURE_CLIENT_ID"),
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    scopes={
        f'api://{os.getenv("AZURE_CLIENT_ID")}/user_impersonation': 'user_impersonation',
    }
)