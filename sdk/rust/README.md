# HiTechCloud hitechcloud-tools-sdk — Rust SDK

> **English** | [Tiếng Việt](README.vi.md)

---

> **Not maintained, paths are wrong.** The endpoint paths in this stub were derived from names (for example `/api/banks/2` instead of `/api/banks/{code}`) and most of them return 404. Use the Python, Node.js, PHP, Go, Ruby, Java or C# SDK, or call the HTTP API from [`openapi.json`](../../openapi.json).

> **Status:** Planned — contributions welcome!

## Installation

```toml
[dependencies]
hitechcloud_tools_sdk = "0.1.0"
```

## Quick Start

```rust
use hitechcloud_tools_sdk::Client;

#[tokio::main]
async fn main() {
    let client = Client::new(Some("https://api-tools.hitechcloud.vn"), "your-api-key", Some(30), Some(3));
    let result = client.chuyen_doi_and_dinh_dang.barcode_check_digit(None).await.unwrap();
    println!("{:?}", result);
}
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
