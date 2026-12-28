# HiTechCloud hitechcloud-tools-sdk — Kotlin SDK

> **English** | [Tiếng Việt](README.vi.md)

---

> **Not maintained, paths are wrong.** The endpoint paths in this stub were derived from names (for example `/api/banks/2` instead of `/api/banks/{code}`) and most of them return 404. Use the Python, Node.js, PHP, Go, Ruby, Java or C# SDK, or call the HTTP API from [`openapi.json`](../../openapi.json).

> **Status:** Planned — contributions welcome!

## Installation

```kotlin
dependencies {
    implementation("vn.hitechcloud:hitechcloud-tools-sdk:1.0.0")
}
```

## Quick Start

```kotlin
import vn.hitechcloud.sdk.Client

val client = Client(
    baseUrl = "https://api-tools.hitechcloud.vn",
    apiKey = "your-api-key"
)

val result = client.chuyenDoiAndDinhDang.barcodeCheckDigit()
println(result)
client.close()
```

## Resources

| Resource | Description | Methods |
|----------|-------------|---------|
| `chuyenDoiAndDinhDang` | Conversion & Formatting | 37 |
| `congCuLapTrinh` | Developer Tools | 23 |
| `doanhNghiepAndThue` | Business & Tax | 64 |
| `duLieuVietNam` | Vietnam Data | 64 |
| `duocPhamAndYTe` | Pharma & Healthcare | 5 |
| `emailAndDns` | Email & DNS | 17 |
| `maHoaAndKiemTra` | Encryption & Validation | 28 |
| `mangAndHaTang` | Network & Infrastructure | 43 |
| `phapLyAndThuTuc` | Legal & Procedures | 26 |
| `qrAndThanhToan` | QR & Payments | 5 |
| `seoAndWeb` | SEO & Web | 12 |
| `taiChinhAndTyGia` | Finance & Exchange Rates | 15 |
| `tenMienAndSsl` | Domains & SSL | 52 |
| `thoiGianAndLich` | Time & Calendar | 17 |
| `xuatNhapKhauAndLogistics` | Import/Export & Logistics | 15 |

## License

MIT
