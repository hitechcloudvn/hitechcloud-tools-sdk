# Hướng dẫn C#

> [English](csharp.md) | **Tiếng Việt**

---

## Cài đặt

GitHub Packages NuGet `HiTechCloud.Tools` 2.0.0 (cần token GitHub), hoặc tham chiếu dự án `sdk/csharp/HiTechCloud.Tools`

## Sử dụng

```csharp
// Basic usage example for HiTechCloud Tools C# SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools C# SDK
//
// Set your API key: / Đặt API key của bạn:
//   export HITECHCLOUD_TOOLS_API_KEY=your-api-key
using HiTechCloud.Tools;

var client = new HiTechCloudToolsClient(Environment.GetEnvironmentVariable("HITECHCLOUD_TOOLS_API_KEY")!);

// GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
Console.WriteLine(await client.MangAndHaTang.GeoipLookupByIp("8.8.8.8"));

// Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
Console.WriteLine(await client.TenMienAndSsl.DomainWhoisByDomain("hitechcloud.vn"));
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối. Toàn bộ phương thức: [api-reference.vi.md](../api-reference.vi.md).
