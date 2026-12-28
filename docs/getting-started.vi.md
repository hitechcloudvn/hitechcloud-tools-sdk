# Bắt đầu nhanh

> [English](getting-started.md) | **Tiếng Việt**

---

## Cài đặt

Gói chưa có trên registry công khai; cài từ GitHub Release hoặc git tag theo bảng trong [README](../README.vi.md#cài-đặt) và các [hướng dẫn theo ngôn ngữ](guides/).

## Xác thực

Tools API sử dụng xác thực bằng API key thông qua header `X-API-Key`.

```python
from hitechcloud_tools import HiTechCloudTools

client = HiTechCloudTools(api_key="your-api-key")
```
