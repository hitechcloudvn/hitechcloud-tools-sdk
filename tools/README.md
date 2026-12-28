# Development Tools

> **English** | [Tiếng Việt](README.vi.md)

---

| Script | Purpose |
|---|---|
| `fetch_routes.py` | Refresh `routes.json` from `GET https://api-tools.hitechcloud.vn/api/v1/portal/docs` (one request); `--check` compares only |
| `generate.py` | Write `openapi.json`, `docs/api-reference*.md` and the Python, Node.js, PHP, Go, Ruby, Java and C# resources from `routes.json` |
| `probe_routes.py` | Probe a few GET routes without a key (401 = exists, 404 = wrong); 1.5 s between requests, stops at 429 |

```bash
python3 tools/fetch_routes.py && python3 tools/generate.py
python3 tools/probe_routes.py --sample 12
```
