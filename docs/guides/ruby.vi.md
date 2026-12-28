# Hướng dẫn Ruby

> [English](ruby.md) | **Tiếng Việt**

---

## Cài đặt

Gemfile: `gem "hitechcloud_tools", git: "https://github.com/hitechcloudvn/hitechcloud-tools-sdk", tag: "v2.0.0", glob: "sdk/ruby/*.gemspec"`

## Sử dụng

```ruby
#!/usr/bin/env ruby
# frozen_string_literal: true

# Basic usage example for HiTechCloud Tools Ruby SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools Ruby SDK
#
# Set your API key: / Đặt API key của bạn:
#   export HITECHCLOUD_TOOLS_API_KEY=your-api-key
require 'hitechcloud_tools'

client = HiTechCloudTools::Client.new(api_key: ENV.fetch('HITECHCLOUD_TOOLS_API_KEY'))

# GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
puts client.mang_and_ha_tang.geoip_lookup_by_ip('8.8.8.8')

# Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
puts client.ten_mien_and_ssl.domain_whois_by_domain('hitechcloud.vn')

# Bank exchange rates: GET /api/fx/rates / Tỷ giá ngân hàng
puts client.tai_chinh_and_ty_gia.fx_rates
```

Tham số đường dẫn là đối số theo thứ tự; tham số truy vấn (GET) hoặc thân yêu cầu (POST) đặt cuối. Toàn bộ phương thức: [api-reference.vi.md](../api-reference.vi.md).
