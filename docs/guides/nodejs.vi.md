# Hướng dẫn Node.js

> [English](nodejs.md) | **Tiếng Việt**

---

## Cài đặt

`npm install https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/download/v2.0.0/hitechcloudvn-hitechcloud-tools-sdk-2.0.0.tgz`

## Sử dụng

```javascript
#!/usr/bin/env node
/**
 * Basic usage example for HiTechCloud Tools Node.js SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools Node.js SDK
 *
 * Set your API key: / Đặt API key của bạn:
 *   export HITECHCLOUD_TOOLS_API_KEY=your-api-key
 */
const { HiTechCloudTools } = require('@hitechcloudvn/hitechcloud-tools-sdk');

async function main() {
  const client = new HiTechCloudTools({ apiKey: process.env.HITECHCLOUD_TOOLS_API_KEY });

  // GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
  console.log(await client.mang_and_ha_tang.geoipLookupByIp('8.8.8.8'));

  // Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
  console.log(await client.ten_mien_and_ssl.domainWhoisByDomain('hitechcloud.vn'));

  // Bank exchange rates: GET /api/fx/rates / Tỷ giá ngân hàng
  console.log(await client.tai_chinh_and_ty_gia.fxRates());
}

main().catch((err) => { console.error(err); process.exit(1); });
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối. Toàn bộ phương thức: [api-reference.vi.md](../api-reference.vi.md).
