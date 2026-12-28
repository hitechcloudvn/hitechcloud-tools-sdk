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
