---
sidebar_position: 2
---

# User Login API Guide (Tài liệu API Đăng nhập)

:::note[Portfolio Sample]
This page is a sample authentication guide paired with my live interactive **[OpenAPI 3.0 / Swagger UI Demo](https://khoadinh1629.github.io/-technical-writing-portfolio/)**.  
*(Tài liệu mẫu hướng dẫn xác thực người dùng, đi kèm trang đặc tả tương tác OpenAPI 3.0 / Swagger UI).*
:::

Use this endpoint to authenticate a user and obtain a JWT Bearer `token` for subsequent API requests.

## Endpoint
`POST https://api.example.com/v1/login`

:::tip[Security Best Practice]
Always transmit credentials over HTTPS and keep your Bearer `token` secret—never commit real tokens into public Git repositories.
:::

## Request Body (`application/json`)
```json
{
  "email": "user@example.com",
  "password": "12.34-5abcUSER"
}
```

## Responses

### Success (`200 OK`)
```json
{
  "status": "success",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
}
```

### Unauthorized (`401 Unauthorized`)
```json
{
  "error": "Invalid credentials. Please check your email and password."
}
```

## Runnable Example (`cURL`)
```bash
curl -X POST "https://api.example.com/v1/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "12.34-5abcUSER"}'
```