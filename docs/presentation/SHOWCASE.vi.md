<p align="center"><img src="images/banner-vi.png" alt="SDK HiTechCloud Tools"></p>

# Showcase: SDK HiTechCloud Tools

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

482 endpoint tra cứu và chuyển đổi của HiTechCloud Tools API trong bảy ngôn ngữ.

Tải về: [PowerPoint](hitechcloud-tools-sdk-vi.pptx) · [PDF](hitechcloud-tools-sdk-vi.pdf)

## Một khoá thay cho nhiều dịch vụ nhỏ

| Trước đây | Với dự án này |
| --- | --- |
| WHOIS, tỷ giá, mã QR mỗi thứ một nhà cung cấp | Một client với 15 nhóm |
| Mã client lệch dần so với API | Sinh từ danh sách route và đối chiếu trong CI |
| Gõ tay đường dẫn rồi gõ sai | Mỗi endpoint một hàm có tên |

## Tra cứu được những gì

<img src="images/features-vi.png" alt="Mạng và tên miền; Doanh nghiệp và thuế; Dữ liệu Việt Nam; Thời gian và lịch; Chuyển đổi; Tài chính và QR">

## SDK theo sát API ra sao

<img src="images/flow-vi.png" alt="Chụp danh sách → Sinh mã → Đối chiếu → Phát hành">

## Trong kho mã có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| sdk/ (bảy ngôn ngữ) | Python, Node.js, PHP, Go, Ruby, Java và C#, sinh từ danh sách route |
| sdk/ (ngôn ngữ khác) | Bản mẫu cũ, đường dẫn sai; đừng dùng |
| openapi.json | Đặc tả của 482 endpoint |
| tools/ | Script lấy danh sách route và sinh mã |
| examples/, mcp/ | Mỗi ngôn ngữ một ví dụ và một máy chủ MCP |

## Lần tra cứu đầu tiên

1. Tạo khoá API tại tools.hitechcloud.vn
2. Cài SDK từ git tag hoặc bản phát hành
3. Gọi thử một hàm, ví dụ tra vị trí IP

```bash
R=https://github.com/hitechcloudvn/hitechcloud-tools-sdk
git clone -b v2.0.0 $R tools-sdk
pip install ./tools-sdk/sdk/python
export HITECHCLOUD_TOOLS_API_KEY=...
python3 - <<'PY'
import os
from hitechcloud_tools import HiTechCloudTools
client = HiTechCloudTools(
    api_key=os.environ["HITECHCLOUD_TOOLS_API_KEY"])
print(client.mang_and_ha_tang.geoip_lookup_by_ip("8.8.8.8"))
PY
```

## Điều cần biết

- **Chỉ bảy ngôn ngữ.** Rust, Kotlin, Swift, Dart và các thư mục khác là bản mẫu cũ, đường dẫn sai
- **Chưa có trên registry công khai.** Cài từ git tag hoặc tệp trong GitHub Release
- **Hạn mức.** Vượt hạn mức, API trả 429 kèm Retry-After

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-tools-sdk-vi.pdf)
