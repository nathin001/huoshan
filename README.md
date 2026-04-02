# Volcengine Ark Proxy

## 1) Install

```bash
pip install -r requirements.txt
```

## 2) Set credentials

PowerShell:

```powershell
$env:VOLC_ACCESS_KEY="<YOUR_ACCESS_KEY>"
$env:VOLC_SECRET_KEY="<YOUR_SECRET_KEY>"
$env:VOLC_REGION="cn-beijing"
$env:PROXY_AUTH_KEY="<YOUR_PROXY_AUTH_KEY>"
```

Linux:

```bash
export VOLC_ACCESS_KEY="<YOUR_ACCESS_KEY>"
export VOLC_SECRET_KEY="<YOUR_SECRET_KEY>"
export VOLC_REGION="cn-beijing"
export PROXY_AUTH_KEY="<YOUR_PROXY_AUTH_KEY>"
```

## 3) Run service

```bash
python -m uvicorn volc_ark_proxy:app --host 0.0.0.0 --port 8003
```

## 4) Auth rule (required)

- Header: `Authorization`
- Value can be:
  - `Bearer <YOUR_PROXY_AUTH_KEY>`
  - or directly `<YOUR_PROXY_AUTH_KEY>`

## 5) API: CreateAssetGroup

`POST /ark/create-asset-group`

## 6) API: CreateAsset

`POST /ark/create-asset`

Example:

```bash
curl -X POST "http://127.0.0.1:8003/ark/create-asset" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <YOUR_PROXY_AUTH_KEY>" \
  -d '{
    "GroupId": "<ASSET_GROUP_ID>",
    "URL": "https://example.com/demo.png",
    "AssetType": "Image",
    "Name": "avatar-demo",
    "ProjectName": "default"
  }'
```

Fields:
- `GroupId` required
- `URL` required
- `AssetType` required (`Image` / `Video` / `Audio`)
- `Name` optional
- `ProjectName` optional, default is `default`

## 7) API: GetAsset

`POST /ark/get-asset`

Example:

```bash
curl -X POST "http://127.0.0.1:8003/ark/get-asset" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <YOUR_PROXY_AUTH_KEY>" \
  -d '{
    "Id": "<ASSET_ID>",
    "ProjectName": "default"
  }'
```

Fields:
- `Id` required
- `ProjectName` optional, default is `default`
