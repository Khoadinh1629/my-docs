---
sidebar_position: 3
---

# 5G & AI GPU Cloud API (Tài liệu API)

Use this endpoint to rent an NVIDIA A100 GPU instance for Deep Learning training.
(Sử dụng endpoint này để khởi tạo máy chủ GPU NVIDIA A100 huấn luyện mô hình Deep Learning).

## Dashboard Preview
![GPU Dashboard Preview](./gpu-screen.png)

## Endpoint
`POST https://api.example.com/v1/gpu-instances`

:::warning
Make sure you include your `Bearer token` in the `Authorization` header!
:::

## Request Payload (JSON)
```json
{
  "instance_name": "5G_Mobility_DL_Trainer",
  "gpu_model": "NVIDIA_A100_80GB",
  "count": 2,
  "auto_stop": true
}
```

## Success Response (`200 OK`)
```json
{
  "status": "running",
  "instance_id": "gpu-hcm-9901",
  "ip_address": "103.1.2.3"
}
```

## Runnable Code Examples

### 1. Command Line (`cURL`)
```bash
curl -X POST "https://api.example.com/v1/gpu-instances" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"instance_name": "5G_Mobility_DL_Trainer", "gpu_model": "NVIDIA_A100_80GB", "count": 2, "auto_stop": true}'
```

### 2. Python (`requests`)
```python
import requests

url = "https://api.example.com/v1/gpu-instances"
headers = {"Authorization": "Bearer YOUR_TOKEN"}
payload = {
    "instance_name": "5G_Mobility_DL_Trainer",
    "gpu_model": "NVIDIA_A100_80GB",
    "count": 2,
    "auto_stop": True
}

response = requests.post(url, headers=headers, json=payload, timeout=10)
print(response.status_code)
print(response.json())
```