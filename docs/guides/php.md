# PHP guide

> **English** | [Tiếng Việt](php.vi.md)

---

## Install

download the [release](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/tag/v2.0.0) source, then `composer config repositories.hitechcloud-tools path ./hitechcloud-tools-sdk-2.0.0/sdk/php && composer require "hitechcloud/tools-sdk:*@dev"`

## Usage

```php
<?php
/**
 * Basic usage example for HiTechCloud Tools PHP SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools PHP SDK
 *
 * Set your API key: / Đặt API key của bạn:
 *   export HITECHCLOUD_TOOLS_API_KEY=your-api-key
 */
require __DIR__ . '/vendor/autoload.php';

use HiTechCloud\Tools\HiTechCloudTools;

$client = new HiTechCloudTools(apiKey: getenv('HITECHCLOUD_TOOLS_API_KEY'));

// GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
print_r($client->mang_and_ha_tang->geoipLookupByIp('8.8.8.8'));

// Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
print_r($client->ten_mien_and_ssl->domainWhoisByDomain('hitechcloud.vn'));

// Bank exchange rates: GET /api/fx/rates / Tỷ giá ngân hàng
print_r($client->tai_chinh_and_ty_gia->fxRates());
```

Path parameters are positional arguments; query (GET) or body (POST) parameters go last. Every method: [api-reference.md](../api-reference.md).
