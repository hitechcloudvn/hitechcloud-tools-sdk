# HiTechCloud Tools SDK - Node.js

> [English](README.md) | **Tiếng Việt**

---

SDK Node.js cho HiTechCloud Tools API (482 endpoint, 15 nhóm), sinh bởi `tools/generate.py` từ danh sách route thật. Cài đặt, nhóm và xác thực: xem [README chính](../../README.vi.md); toàn bộ phương thức: [docs/api-reference.vi.md](../../docs/api-reference.vi.md).

## Cài đặt

```bash
npm install https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/download/v2.0.0/hitechcloudvn-hitechcloud-tools-sdk-2.0.0.tgz
```

## Bắt đầu nhanh

```javascript
const { HiTechCloudTools } = require("@hitechcloudvn/hitechcloud-tools-sdk");

const client = new HiTechCloudTools({ apiKey: "your-api-key" });
await client.mang_and_ha_tang.geoipLookupByIp("8.8.8.8");          // GET /api/geoip/lookup/{ip}
await client.ten_mien_and_ssl.domainWhoisByDomain("example.com");   // GET /api/domain/whois/{domain}
await client.tai_chinh_and_ty_gia.fxRates({ date: "2026-12-01" });  // GET /api/fx/rates?date=...
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối.

## Giấy phép

MIT
