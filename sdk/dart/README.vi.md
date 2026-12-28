# HiTechCloud hitechcloud-tools-sdk — Dart SDK

> [English](README.md) | **Tiếng Việt**

---

> **Không còn bảo trì, đường dẫn sai.** Đường dẫn endpoint trong bản mẫu này sinh từ tên (ví dụ `/api/banks/2` thay vì `/api/banks/{code}`) và phần lớn trả 404. Hãy dùng SDK Python, Node.js, PHP, Go, Ruby, Java hoặc C#, hoặc gọi HTTP API theo [`openapi.json`](../../openapi.json).

> **Trạng thái:** Đã lên kế hoạch — hoan nghênh đóng góp!

## Cài đặt

```yaml
dependencies:
  hitechcloud_tools_sdk: ^1.0.0
```

## Bắt đầu nhanh

```dart
import 'package:hitechcloud_tools_sdk/hitechcloud_tools_sdk.dart';

void main() async {
  final client = Client(baseUrl: 'https://api-tools.hitechcloud.vn', apiKey: 'your-api-key');
  final result = await client.chuyenDoiAndDinhDang.barcodeCheckDigit();
  print(result);
}
```

## Tài nguyên

| Tài nguyên | Mô tả | Phương thức |
|----------|-------------|---------|
| `chuyenDoiAndDinhDang` | Chuyển đổi & Định dạng | 37 |
| `congCuLapTrinh` | Công cụ lập trình | 23 |
| `doanhNghiepAndThue` | Doanh nghiệp & Thuế | 64 |
| `duLieuVietNam` | Dữ liệu Việt Nam | 64 |
| `duocPhamAndYTe` | Dược phẩm & Y tế | 5 |
| `emailAndDns` | Email & DNS | 17 |
| `maHoaAndKiemTra` | Mã hóa & Kiểm tra | 28 |
| `mangAndHaTang` | Mạng & Hạ tầng | 43 |
| `phapLyAndThuTuc` | Pháp lý & Thủ tục | 26 |
| `qrAndThanhToan` | QR & Thanh toán | 5 |
| `seoAndWeb` | SEO & Web | 12 |
| `taiChinhAndTyGia` | Tài chính & Tỷ giá | 15 |
| `tenMienAndSsl` | Tên miền & SSL | 52 |
| `thoiGianAndLich` | Thời gian & Lịch | 17 |
| `xuatNhapKhauAndLogistics` | Xuất nhập khẩu & Logistics | 15 |

## Giấy phép

MIT
