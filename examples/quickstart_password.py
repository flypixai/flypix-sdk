# /// script
# requires-python = ">=3.10"
# dependencies = ["flypix"]
# ///

"""
FlyPix SDK quickstart (username / password login)
=================================================

Same flow as quickstart.py, but authenticates with username + password
instead of an API key, and looks up the tenant id if you don't pass one.

    FLYPIX_USERNAME=... FLYPIX_PASSWORD=... TIFF_PATH=./some.tiff BASE_URL=https://<dev-api> \
        uv run examples/quickstart_password.py

Password login is not available when the tenant's identity provider is DESP.
"""

import os
import sys

from flypix import Flypix, models
from flypix.models.errormodel import ErrorModel

# Reuse the helpers (and TIFF_PATH / MODEL_ID / BASE_URL / PROJECT_NAME config)
# from the API-key quickstart.
from quickstart import (
    BASE_URL,
    MODEL_ID,
    PROJECT_NAME,
    fetch_features,
    upload_tiff,
    wait_for_inference,
    wait_until_ready,
)

USERNAME = os.getenv("FLYPIX_USERNAME") or ""
PASSWORD = os.getenv("FLYPIX_PASSWORD") or ""
# Optional: if unset, the first tenant of the user is used.
TENANT_ID = os.getenv("TENANT_ID") or ""

def login() -> str:
    """Exchange username / password for a bearer access token."""
    with Flypix(server_url=BASE_URL) as anon:
        res = anon.auth.login_with_password(username=USERNAME, password=PASSWORD)
    if isinstance(res, ErrorModel):
        sys.exit(f"Login failed: {res.detail}")
    print(f"Logged in as {USERNAME} (token expires in {res.expires_in}s)")
    return res.access_token


def resolve_tenant_id(client: Flypix) -> str:
    if TENANT_ID:
        return TENANT_ID
    tenants = client.users.get_tenants_for_user()
    if isinstance(tenants, ErrorModel):
        sys.exit(f"Could not list tenants: {tenants.detail}")
    if not tenants:
        sys.exit("User has no tenants.")
    for t in tenants:
        print(f"  tenant: {t.name} ({t.tenant_id})")
    print(f"Using tenant {tenants[0].name} ({tenants[0].tenant_id})")
    return tenants[0].tenant_id


def main() -> None:
    token = login()
    security = models.security.Security(bearer_auth=token)
    with Flypix(security=security, server_url=BASE_URL) as client:
        tenant_id = resolve_tenant_id(client)

        print(f"Creating project '{PROJECT_NAME}'...")
        project = client.projects.create_project(tenant_id=tenant_id, name=PROJECT_NAME)
        if isinstance(project, ErrorModel):
            sys.exit(f"  -> error creating project: {project.detail}")
        print(f"  -> created project {project.project_id}")

        raster_id = upload_tiff(client, tenant_id, project.project_id)
        wait_until_ready(client, raster_id)

        print(f"Applying model {MODEL_ID}...")
        inference = client.models.apply_model_on_raster(model_id=MODEL_ID, raster_id=raster_id)
        if isinstance(inference, ErrorModel):
            sys.exit(f"  -> error applying model: {inference.detail}")
        print(f"  -> started inference {inference.inference_id}")

        wait_for_inference(client, inference.inference_id)
        fetch_features(client, raster_id)

        print("\nDone!")
        print(f"  project id:   {project.project_id}")
        print(f"  file id:      {raster_id}")
        print(f"  inference id: {inference.inference_id}")


if __name__ == "__main__":
    main()
