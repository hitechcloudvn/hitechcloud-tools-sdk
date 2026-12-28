# Hướng dẫn Java

> [English](java.md) | **Tiếng Việt**

---

## Cài đặt

GitHub Packages `vn.hitechcloud:hitechcloud-tools-sdk:2.0.0` (cần token GitHub), hoặc `mvn install` trong `sdk/java` của mã nguồn bản phát hành

## Sử dụng

```java
/*
 * Basic usage example for HiTechCloud Tools Java SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools Java SDK
 *
 * Set your API key: / Đặt API key của bạn:
 *   export HITECHCLOUD_TOOLS_API_KEY=your-api-key
 */
import vn.hitechcloud.tools.HiTechCloudToolsClient;

public class BasicUsage {
    public static void main(String[] args) throws Exception {
        HiTechCloudToolsClient client = new HiTechCloudToolsClient(System.getenv("HITECHCLOUD_TOOLS_API_KEY"));

        // GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
        System.out.println(client.mangAndHaTang.geoipLookupByIp("8.8.8.8", null));

        // Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
        System.out.println(client.tenMienAndSsl.domainWhoisByDomain("hitechcloud.vn", null));
    }
}
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối. Toàn bộ phương thức: [api-reference.vi.md](../api-reference.vi.md).
