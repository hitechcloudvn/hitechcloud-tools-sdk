# C# guide

> **English** | [Tiếng Việt](csharp.vi.md)

---

## Install

GitHub Packages NuGet `HiTechCloud.Tools` 2.0.0 (needs a GitHub token), or a project reference to `sdk/csharp/HiTechCloud.Tools`

## Usage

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

Path parameters are positional arguments; query (GET) or body (POST) parameters go last. Every method: [api-reference.md](../api-reference.md).
