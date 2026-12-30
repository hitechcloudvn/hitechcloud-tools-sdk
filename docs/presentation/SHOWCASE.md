<p align="center"><img src="images/banner-en.png" alt="HiTechCloud Tools SDK"></p>

# HiTechCloud Tools SDK: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

482 lookup and conversion endpoints of the HiTechCloud Tools API in seven languages.

Download: [PowerPoint](hitechcloud-tools-sdk-en.pptx) · [PDF](hitechcloud-tools-sdk-en.pdf)

## One key instead of many small services

| Before | With this project |
| --- | --- |
| WHOIS, exchange rates and QR codes come from different vendors | One client with 15 groups |
| Client code drifts away from the API | Generated from the route list and compared in CI |
| Paths are typed by hand and mistyped | A named method for each endpoint |

## What you can look up

<img src="images/features-en.png" alt="Network and domains; Business and tax; Vietnam data; Time and calendar; Conversion; Finance and QR">

## How the SDK follows the API

<img src="images/flow-en.png" alt="Snapshot → Generate → Check → Release">

## What is in the repository

| Part | What it does |
| --- | --- |
| sdk/ (seven languages) | Python, Node.js, PHP, Go, Ruby, Java and C#, generated from the route list |
| sdk/ (other languages) | Old stubs with wrong paths; do not use them |
| openapi.json | Specification of all 482 endpoints |
| tools/ | Scripts that fetch the routes and generate the code |
| examples/, mcp/ | One example per language and an MCP server |

## First lookup

1. Create an API key at tools.hitechcloud.vn
2. Install the SDK from the git tag or release
3. Call one method, for example an IP lookup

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

## Good to know

- **Seven languages only.** Rust, Kotlin, Swift, Dart and other folders are old stubs with wrong paths
- **Not on public registries yet.** Install from the git tag or the files of the GitHub release
- **Quota.** Over the limit the API answers 429 with Retry-After

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-tools-sdk-en.pdf)
