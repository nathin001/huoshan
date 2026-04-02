import os
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

import volcenginesdkcore
from volcenginesdkcore.rest import ApiException


class CreateAssetGroupInput(BaseModel):
    name: str = Field(alias="Name")
    description: Optional[str] = Field(default=None, alias="Description")
    group_type: str = Field(alias="GroupType")
    project_name: Optional[str] = Field(default=None, alias="ProjectName")

    model_config = ConfigDict(populate_by_name=True)


def build_api_client() -> volcenginesdkcore.ApiClient:
    ak = os.getenv("VOLC_ACCESS_KEY")
    sk = os.getenv("VOLC_SECRET_KEY")
    region = os.getenv("VOLC_REGION", "cn-beijing")

    if not ak or not sk:
        raise RuntimeError("VOLC_ACCESS_KEY / VOLC_SECRET_KEY not configured")

    configuration = volcenginesdkcore.Configuration()
    configuration.ak = ak
    configuration.sk = sk
    configuration.region = region
    return volcenginesdkcore.ApiClient(configuration)


def verify_request_auth(request: Request) -> None:
    expected_key = os.getenv("PROXY_AUTH_KEY")
    if not expected_key:
        raise HTTPException(status_code=500, detail="PROXY_AUTH_KEY not configured")

    auth = request.headers.get("Authorization", "").strip()
    if not auth:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    provided = auth
    if auth.lower().startswith("bearer "):
        provided = auth[7:].strip()

    if provided != expected_key:
        raise HTTPException(status_code=401, detail="Invalid authorization key")


def build_request_body(payload: CreateAssetGroupInput) -> Dict[str, Any]:
    body: Dict[str, Any] = {
        "Name": payload.name,
        "GroupType": payload.group_type,
    }
    if payload.description is not None:
        body["Description"] = payload.description
    if payload.project_name is not None:
        body["ProjectName"] = payload.project_name
    return body


app = FastAPI(title="Volcengine Ark Proxy")


@app.get("/healthz")
def healthz() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/ark/create-asset-group")
async def create_asset_group(request: Request, payload: CreateAssetGroupInput) -> Any:
    verify_request_auth(request)

    try:
        api_client = build_api_client()
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    body = build_request_body(payload)

    try:
        # Universal style call:
        # Action=CreateAssetGroup, Version=2024-01-01, Service=ark
        return api_client.call_api(
            '/CreateAssetGroup/2024-01-01/ark/post/application_json/',
            'POST',
            path_params={},
            query_params=[],
            header_params={"Content-Type": "application/json", "Accept": "application/json"},
            body=body,
            post_params=[],
            files={},
            auth_settings=['volcengineSign'],
            response_type='object',
            _return_http_data_only=True,
        )
    except ApiException as exc:
        raise HTTPException(status_code=502, detail=f"Volcengine API error: {exc}") from exc
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Unexpected error: {exc}") from exc
