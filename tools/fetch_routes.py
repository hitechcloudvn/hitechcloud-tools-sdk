#!/usr/bin/env python3
"""Refresh tools/routes.json from the live public route list (one request).

GET https://api-tools.hitechcloud.vn/api/v1/portal/docs is public and lists every public endpoint.
Usage: python3 tools/fetch_routes.py [--check]   (--check: compare only, exit 1 when the snapshot is stale)
"""
from __future__ import annotations

import datetime
import json
import sys
import urllib.request
from pathlib import Path

URL = "https://api-tools.hitechcloud.vn/api/v1/portal/docs"
OUT = Path(__file__).resolve().parent / "routes.json"
KEEP = ("slug", "method", "path", "label", "description", "group", "aliasOf", "availability")


def fetch() -> list[dict]:
    req = urllib.request.Request(URL, headers={"Accept": "application/json", "User-Agent": "hitechcloud-tools-sdk-route-sync"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.load(resp)
    routes = []
    for items in data["byGroup"].values():
        for e in items:
            if e.get("internal"):
                continue
            routes.append({k: e[k] for k in KEEP if e.get(k) is not None})
    routes.sort(key=lambda e: (e["path"], e["method"]))
    if len(routes) != data.get("totalEndpoints", len(routes)):
        print(f"warning: {len(routes)} routes listed, totalEndpoints={data.get('totalEndpoints')}", file=sys.stderr)
    return routes


def main() -> int:
    live = fetch()
    if "--check" in sys.argv:
        old = json.loads(OUT.read_text(encoding="utf-8"))["routes"]
        key = lambda e: (e["method"], e["path"])  # noqa: E731
        gone = sorted(set(map(key, old)) - set(map(key, live)))
        new = sorted(set(map(key, live)) - set(map(key, old)))
        for m, p in gone:
            print(f"::error::route in tools/routes.json no longer served: {m} {p}")
        for m, p in new:
            print(f"::warning::new live route not in the SDK yet: {m} {p}")
        print(f"snapshot {len(old)} routes, live {len(live)}; removed {len(gone)}, added {len(new)}")
        return 1 if gone else 0
    OUT.write_text(json.dumps({"source": URL, "snapshot": datetime.date.today().isoformat(), "routes": live},
                              ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {len(live)} routes to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
