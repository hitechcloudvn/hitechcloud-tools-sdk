# Công cụ phát triển

> [English](README.md) | **Tiếng Việt**

---

| Script | Mục đích |
|---|---|
| `fetch_routes.py` | Làm mới `routes.json` từ `GET https://api-tools.hitechcloud.vn/api/v1/portal/docs` (một request); `--check` chỉ so sánh |
| `generate.py` | Sinh `openapi.json`, `docs/api-reference*.md` và resource Python, Node.js, PHP, Go, Ruby, Java, C# từ `routes.json` |
| `probe_routes.py` | Thăm dò vài route GET không kèm khoá (401 = có, 404 = sai); nghỉ 1,5 s giữa request, dừng khi gặp 429 |

```bash
python3 tools/fetch_routes.py && python3 tools/generate.py
python3 tools/probe_routes.py --sample 12
```
