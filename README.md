# Volcengine Ark CreateAssetGroup Proxy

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

## 3) Run service

```bash
python -m uvicorn volc_ark_proxy:app --host 0.0.0.0 --port 8003
```

## 4) Auth rule (required)

- Header: `Authorization`
- Value can be:
  - `Bearer <YOUR_PROXY_AUTH_KEY>`
  - or directly `<YOUR_PROXY_AUTH_KEY>`

## 5) Call your proxy (curl)

```bash
curl -X POST "http://127.0.0.1:8003/ark/create-asset-group" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <YOUR_PROXY_AUTH_KEY>" \
  -d '{
    "Name": "test",
    "Description": "test",
    "GroupType": "AIGC",
    "ProjectName": "default"
  }'
```

## 6) Request fields

- `Name` required
- `GroupType` required (currently `AIGC`)
- `Description` optional
- `ProjectName` optional (default project is `default`)
