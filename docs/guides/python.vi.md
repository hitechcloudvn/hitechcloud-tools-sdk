# Hướng dẫn Python

> [English](python.md) | **Tiếng Việt**

---

## Cài đặt

`pip install "hitechcloud-tools-sdk @ git+https://github.com/hitechcloudvn/hitechcloud-tools-sdk@v2.0.0#subdirectory=sdk/python"` (hoặc file wheel đính kèm [bản phát hành](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/tag/v2.0.0))

## Sử dụng

```python
#!/usr/bin/env python3
"""Basic usage example for HiTechCloud Tools Python SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools Python SDK.

Set your API key: / Đặt API key của bạn:
    export HITECHCLOUD_TOOLS_API_KEY=your-api-key
"""
import os

from hitechcloud_tools import HiTechCloudTools

client = HiTechCloudTools(api_key=os.environ["HITECHCLOUD_TOOLS_API_KEY"])

# GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
print(client.mang_and_ha_tang.geoip_lookup_by_ip("8.8.8.8"))

# Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
print(client.ten_mien_and_ssl.domain_whois_by_domain("hitechcloud.vn"))

# Bank exchange rates: GET /api/fx/rates / Tỷ giá ngân hàng
print(client.tai_chinh_and_ty_gia.fx_rates())

# Vietnamese provinces: GET /api/vn/provinces / Danh sách tỉnh thành
print(client.du_lieu_viet_nam.vn_provinces())
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối. Toàn bộ phương thức: [api-reference.vi.md](../api-reference.vi.md).
