"""Generated resources must call exactly the routes listed in openapi.json."""

import json
import re
from pathlib import Path

from hitechcloud_tools import HiTechCloudTools

ROOT = Path(__file__).resolve().parents[3]
RESOURCES = Path(__file__).resolve().parents[1] / "hitechcloud_tools" / "resources"


def test_resource_paths_match_openapi() -> None:
    spec = json.loads((ROOT / "openapi.json").read_text(encoding="utf-8"))
    expected = {(m.upper(), p) for p, ops in spec["paths"].items() for m in ops}
    found = set()
    for f in RESOURCES.glob("*.py"):
        for m in re.finditer(r'"""(GET|POST|PUT|PATCH|DELETE) (/api/\S+)', f.read_text(encoding="utf-8")):
            found.add((m.group(1), m.group(2).replace("?}", "}")))
    assert found == expected


def test_path_parameters_are_encoded() -> None:
    client = HiTechCloudTools(api_key="test")
    calls = []
    client._http.get = lambda path, params=None: calls.append(("GET", path, params))
    client._http.post = lambda path, data=None: calls.append(("POST", path, data))
    client.qr_and_thanh_toan.banks_by_code("970436")
    client.mang_and_ha_tang.geoip_lookup_by_ip()
    client.mang_and_ha_tang.geoip_lookup_by_ip("2001:db8::1", lang="vi")
    client.ten_mien_and_ssl.domain_whois_by_domain("a b/c")
    client.thoi_gian_and_lich.convert_to_lunar(date="2026-01-01")
    assert calls == [
        ("GET", "/api/banks/970436", None),
        ("GET", "/api/geoip/lookup", None),
        ("GET", "/api/geoip/lookup/2001%3Adb8%3A%3A1", {"lang": "vi"}),
        ("GET", "/api/domain/whois/a%20b%2Fc", None),
        ("POST", "/api/convert-to-lunar", {"date": "2026-01-01"}),
    ]
