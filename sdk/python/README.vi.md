# HiTechCloud Tools SDK - Python

> [English](README.md) | **Tiếng Việt**

---

SDK Python cho HiTechCloud Tools API (482 endpoint, 15 nhóm), sinh bởi `tools/generate.py` từ danh sách route thật. Cài đặt, nhóm và xác thực: xem [README chính](../../README.vi.md); toàn bộ phương thức: [docs/api-reference.vi.md](../../docs/api-reference.vi.md).

## Cài đặt

```bash
pip install "hitechcloud-tools-sdk @ git+https://github.com/hitechcloudvn/hitechcloud-tools-sdk@v2.0.0#subdirectory=sdk/python"
```

## Bắt đầu nhanh

```python
from hitechcloud_tools import HiTechCloudTools

client = HiTechCloudTools(api_key="your-api-key")
client.mang_and_ha_tang.geoip_lookup_by_ip("8.8.8.8")        # GET /api/geoip/lookup/{ip}
client.ten_mien_and_ssl.domain_whois_by_domain("example.com") # GET /api/domain/whois/{domain}
client.tai_chinh_and_ty_gia.fx_rates(date="2026-12-01")       # GET /api/fx/rates?date=...
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối.

## Giấy phép

MIT
