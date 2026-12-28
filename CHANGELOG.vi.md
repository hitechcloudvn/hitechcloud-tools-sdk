# Nhật ký thay đổi

> [English](CHANGELOG.md) | **Tiếng Việt**

---

Mọi thay đổi đáng chú ý của HiTechCloud Tools SDK đều được ghi lại trong tệp này.

## [2.0.0] - 2026-12-29

### Sửa lỗi
- Đường dẫn endpoint trước đây sinh từ tên phương thức thay vì route thật: 232/423 đường dẫn không tồn tại (ví dụ `/api/banks/2` thay vì `/api/banks/{code}`, `/api/convert/to/lunar` thay vì `POST /api/convert-to-lunar`) và không truyền được tham số đường dẫn. Resource của Python, Node.js, PHP, Go, Ruby, Java, C# nay sinh bởi `tools/generate.py` từ danh sách route công khai thật (`GET https://api-tools.hitechcloud.vn/api/v1/portal/docs`, bản chụp `tools/routes.json`): 482 endpoint, 15 nhóm.
- `openapi.json` trước đây có 0 path; nay liệt kê đủ 482 endpoint (448 path) kèm tham số đường dẫn, nhóm, bí danh đã lỗi thời và ghi chú tình trạng nguồn. CI kiểm tra hợp lệ và báo lỗi nếu rỗng.
- README hướng dẫn cài từ registry mà gói chưa được phát hành; nay cài từ GitHub Release hoặc git tag. Bản phát hành đính kèm gói npm, wheel/sdist Python và file OpenAPI.
- Ví dụ và MCP server (`mcp/server.js`) gọi route không tồn tại; nay dùng route thật.

### Thay đổi (không tương thích ngược)
- Tên phương thức theo route: `client.qr_and_thanh_toan.banks_by_code("970436")` (Python/Ruby snake_case, Node.js/PHP/Java camelCase, Go/C# PascalCase). Tham số đường dẫn là đối số theo thứ tự; đoạn tuỳ chọn như `{ip?}` có thể bỏ.
- Module Go đổi thành `github.com/hitechcloudvn/hitechcloud-tools-sdk/sdk/go/v2` (tag `sdk/go/v2.0.0`).
- Mọi gói đánh số 2.0.0.

### Thêm
- Workflow `Routes`: mã sinh phải khớp `tools/routes.json`, bản chụp phải khớp danh sách route trên server, và thăm dò 12 route GET không kèm khoá (401 = route có thật, 404 = sai route; nghỉ 1,5 s giữa các request, dừng khi gặp 429). Chạy khi có PR, push và hằng tuần.

### Chưa sửa
- Bản mẫu Rust, Kotlin, Swift, Dart, C, Clojure, F#, Julia, Objective-C, OCaml, PowerShell, R, Shell vẫn mang đường dẫn sai cũ; README của chúng đã ghi rõ.
- `openapi.json` chỉ khai báo tham số đường dẫn. Tham số truy vấn/thân yêu cầu có ở `GET /api/v1/portal/docs/openapi` (cần khoá API).
- Gói chưa có trên npm, PyPI, Packagist, RubyGems, Maven Central, NuGet.

## [1.1.0] - 2026-11-16

### Đã đổi
- Đồng bộ mã nguồn SDK với các định nghĩa mới nhất của HiTechCloud API Tools
- Ngừng theo dõi các tệp build trong kho mã
- Sửa các quy trình CI/CD (release.yml, ci.yml), các lỗi của client Java/PHP/C# và npm scope cho GitHub Packages

### Thêm
- Tài liệu song ngữ Việt-Anh trên toàn bộ repo (mỗi tài liệu đều có bản
  mirror `.vi.md`).
- Pipeline GitLab CI mirror các test của GitHub Actions, kèm GitLab
  Releases khi có tag `v*`.

## [1.0.0] - 2024-12-01

### Thêm
- Phát hành đầu tiên với 7 SDK ngôn ngữ (Python, Node.js, PHP, Go, Ruby, Java, C#)
- 455 endpoint trên 15 nhóm tài nguyên
- Đặc tả OpenAPI 3.0
- Hỗ trợ Docker
- Các pipeline CI/CD
- Tài liệu toàn diện
