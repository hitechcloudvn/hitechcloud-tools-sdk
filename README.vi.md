<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="SDK HiTechCloud Tools: 482 endpoint tra cứu và chuyển đổi của HiTechCloud Tools API trong bảy ngôn ngữ"></p>

# SDK HiTechCloud Tools

[English](README.md) · **Tiếng Việt**

Một client cho HiTechCloud Tools API: tra tên miền và IP, kiểm SSL và DNS, tỷ giá, âm lịch, dữ liệu doanh nghiệp, địa chỉ, pháp luật Việt Nam, mã QR và nhiều công cụ khác. Mã được sinh từ danh sách route đang chạy nên tên hàm và đường dẫn khớp với máy chủ. Bạn cần khoá API tạo tại [tools.hitechcloud.vn](https://tools.hitechcloud.vn).

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-tools-sdk-vi.pptx), [PDF](docs/presentation/hitechcloud-tools-sdk-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Tra cứu được những gì: Mạng và tên miền; Doanh nghiệp và thuế; Dữ liệu Việt Nam; Thời gian và lịch; Chuyển đổi; Tài chính và QR"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Chụp danh sách → Sinh mã → Đối chiếu → Phát hành"></p>

## Cài đặt

[![CI](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/actions/workflows/ci.yml)
[![Routes](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/actions/workflows/routes.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/actions/workflows/routes.yml)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Các gói chưa có trên registry công khai (npm, PyPI, Packagist, RubyGems, Maven Central, NuGet). Cài từ GitHub Release hoặc git tag:

| Ngôn ngữ | Cài đặt |
|---|---|
| Python 3.10+ | `pip install "hitechcloud-tools-sdk @ git+https://github.com/hitechcloudvn/hitechcloud-tools-sdk@v2.0.0#subdirectory=sdk/python"` (hoặc file wheel đính kèm [bản phát hành](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/tag/v2.0.0)) |
| Node.js 18+ | `npm install https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/download/v2.0.0/hitechcloudvn-hitechcloud-tools-sdk-2.0.0.tgz` |
| PHP 8.0+ | tải mã nguồn [bản phát hành](https://github.com/hitechcloudvn/hitechcloud-tools-sdk/releases/tag/v2.0.0), rồi `composer config repositories.hitechcloud-tools path ./hitechcloud-tools-sdk-2.0.0/sdk/php && composer require "hitechcloud/tools-sdk:*@dev"` |
| Go 1.21+ | `go get github.com/hitechcloudvn/hitechcloud-tools-sdk/sdk/go/v2@v2.0.0` (package `hitechcloudtools`) |
| Ruby 3.1+ | Gemfile: `gem "hitechcloud_tools", git: "https://github.com/hitechcloudvn/hitechcloud-tools-sdk", tag: "v2.0.0", glob: "sdk/ruby/*.gemspec"` |
| Java 11+ | GitHub Packages `vn.hitechcloud:hitechcloud-tools-sdk:2.0.0` (cần token GitHub), hoặc `mvn install` trong `sdk/java` của mã nguồn bản phát hành |
| C# / .NET 8 | GitHub Packages NuGet `HiTechCloud.Tools` 2.0.0 (cần token GitHub), hoặc tham chiếu dự án `sdk/csharp/HiTechCloud.Tools` |

File OpenAPI cũng đính kèm mỗi bản phát hành (`hitechcloud-tools-openapi.json`).

## Ngôn ngữ

| Ngôn ngữ | Trạng thái |
|---|---|
| Python, Node.js, PHP, Go, Ruby, Java, C# | Sinh bởi `tools/generate.py` từ `tools/routes.json`, mọi đường dẫn khớp `openapi.json` |
| Rust, Kotlin, Swift, Dart, C, Clojure, F#, Julia, Objective-C, OCaml, PowerShell, R, Shell | Bản mẫu cũ, **chưa sửa**: đường dẫn trong các thư mục này sinh sai từ tên (ví dụ `/api/banks/2`), đừng dùng; hãy gọi HTTP trực tiếp theo `openapi.json` |

## Bắt đầu nhanh

```python
from hitechcloud_tools import HiTechCloudTools

client = HiTechCloudTools(api_key="your-api-key")
client.mang_and_ha_tang.geoip_lookup_by_ip("8.8.8.8")          # GET /api/geoip/lookup/{ip}
client.ten_mien_and_ssl.domain_whois_by_domain("example.com")   # GET /api/domain/whois/{domain}
client.tai_chinh_and_ty_gia.fx_rates(date="2026-12-01")         # GET /api/fx/rates?date=...
client.thoi_gian_and_lich.convert_to_lunar(date="2026-12-29")   # POST /api/convert-to-lunar
```

```javascript
const { HiTechCloudTools } = require("@hitechcloudvn/hitechcloud-tools-sdk");
const client = new HiTechCloudTools({ apiKey: "your-api-key" });
await client.mang_and_ha_tang.geoipLookupByIp("8.8.8.8");
await client.tai_chinh_and_ty_gia.fxRates({ date: "2026-12-01" });
```

```php
$client = new \HiTechCloud\Tools\HiTechCloudTools(apiKey: 'your-api-key');
$client->ten_mien_and_ssl->domainWhoisByDomain('example.com');
```

```go
client := hitechcloudtools.NewClient("your-api-key")
res, err := client.MangAndHaTang.GeoipLookupByIp("8.8.8.8", nil)
```

## Nhóm API

| # | Nhóm | Thuộc tính client | Endpoints |
|---|---|---|---|
| 1 | Mạng & Hạ tầng | `mang_and_ha_tang` | 53 |
| 2 | Tên miền & SSL | `ten_mien_and_ssl` | 53 |
| 3 | Email & DNS | `email_and_dns` | 17 |
| 4 | Công cụ lập trình | `cong_cu_lap_trinh` | 30 |
| 5 | SEO & Web | `seo_and_web` | 14 |
| 6 | Dữ liệu Việt Nam | `du_lieu_viet_nam` | 67 |
| 7 | Xuất nhập khẩu & Logistics | `xuat_nhap_khau_and_logistics` | 15 |
| 8 | Dược phẩm & Y tế | `duoc_pham_and_y_te` | 5 |
| 9 | Mã hoá & Kiểm tra | `ma_hoa_and_kiem_tra` | 41 |
| 10 | Chuyển đổi & Định dạng | `chuyen_doi_and_dinh_dang` | 47 |
| 11 | Thời gian & Lịch | `thoi_gian_and_lich` | 20 |
| 12 | Tài chính & Tỷ giá | `tai_chinh_and_ty_gia` | 18 |
| 13 | Pháp lý & Thủ tục | `phap_ly_and_thu_tuc` | 28 |
| 14 | QR & Thanh toán | `qr_and_thanh_toan` | 6 |
| 15 | Doanh nghiệp & Thuế | `doanh_nghiep_and_thue` | 68 |

Danh sách đầy đủ: [docs/api-reference.vi.md](docs/api-reference.vi.md)

## Xác thực

Mọi yêu cầu gửi khoá API trong header `X-API-Key` (tạo khoá tại <https://tools.hitechcloud.vn>):

```bash
curl -H "X-API-Key: $HITECHCLOUD_TOOLS_API_KEY" https://api-tools.hitechcloud.vn/api/geoip/lookup/8.8.8.8
```

Thiếu khoá: `401`. Vượt hạn mức: `429` kèm `Retry-After`.

## Danh sách route và sinh mã

1. `tools/routes.json`: bản chụp danh sách route công khai (`python3 tools/fetch_routes.py` để làm mới, một request).
2. `python3 tools/generate.py`: sinh `openapi.json`, `docs/api-reference*.md` và lớp resource của 7 ngôn ngữ.
3. Workflow `Routes`: kiểm tra mã sinh khớp bản chụp, bản chụp khớp server, và thăm dò 12 route GET không kèm khoá (401 = route có thật, 404 = sai route; nghỉ 1,5 s giữa các request, dừng khi gặp 429).

`openapi.json` chỉ khai báo tham số đường dẫn; tham số truy vấn/thân yêu cầu đầy đủ có ở `GET /api/v1/portal/docs/openapi` (cần khoá API) và trang mô tả từng endpoint `GET /api/v1/portal/docs/endpoints/{slug}`.

## Tài liệu

- [Bắt đầu nhanh](docs/getting-started.vi.md)
- [Xác thực](docs/authentication.vi.md)
- [Tham chiếu API](docs/api-reference.vi.md)
- [Xử lý lỗi](docs/error-handling.vi.md)
- [Đặc tả OpenAPI](openapi.json)

## Máy chủ MCP

[`mcp/`](mcp/README.vi.md) là máy chủ Node.js cung cấp cho trợ lý AI một số công cụ gọi API này. Máy chủ chạy trên máy bạn, bằng thông tin xác thực của bạn.

## Giấy phép

MIT, xem [LICENSE](LICENSE). © HiTechCloud Vietnam

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.vi.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.vi.md)
