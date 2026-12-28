# Getting Started

> **English** | [Tiếng Việt](getting-started.vi.md)

---

## Installation

Packages are not on the public registries yet; install from the GitHub Release or git tag as shown in the [README](../README.md#install) and the [language guides](guides/).

## Authentication

The Tools API uses API key authentication via the `X-API-Key` header.

```python
from hitechcloud_tools import HiTechCloudTools

client = HiTechCloudTools(api_key="your-api-key")
```
