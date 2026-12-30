#!/usr/bin/env python3
"""Probe a small sample of GET routes from openapi.json without an API key.

An existing route answers 401 (no key) or 2xx; 404 means the SDK points at a route the server does not have.
The API is rate-limited per IP: one request at a time, a pause between requests, and the probe stops at the
first 429 (counted as inconclusive, not as a failure).
Usage: python3 tools/probe_routes.py [--sample N] [--delay SECONDS]
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent / "openapi.json"
# placeholder values that satisfy route constraints (some routes only match a valid IP, number, ...)
SAMPLES = {
    "ip": "8.8.8.8", "asn": "13335", "domain": "example.com", "domainName": "example.com", "year": "2026",
    "iso": "VN", "country": "VN", "code": "1", "id": "1", "number": "1", "port": "443", "prefixLength": "24",
    "cityId": "1", "wardId": "1", "level": "1", "mst": "0100109106", "taxCode": "0100109106", "hash": "abc",
    "cve": "CVE-2021-44228", "lei": "5493001KJTIIGC8Y1R12", "duns": "150483782", "fingerprint": "abc",
}
# routes whose parameter has another format than the shared placeholder above
PATH_SAMPLES = {
    # the server only matches a record id in UUID form
    "/api/licence/form-contracts/records/{id}": {"id": "00000000-0000-4000-8000-000000000000"},
}


def status(url: str) -> int:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "hitechcloud-tools-sdk-route-probe"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=12)
    ap.add_argument("--delay", type=float, default=1.5)
    ap.add_argument("--seed", default=time.strftime("%Y-%m-%d"))
    a = ap.parse_args()
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    base = spec["servers"][0]["url"].rstrip("/")
    # only routes whose path parameters have a known-valid placeholder
    gets = sorted(p for p, ops in spec["paths"].items()
                  if "get" in ops and all(n in SAMPLES for n in re.findall(r"\{([^}]+)\}", p)))
    if not gets:
        print("::error::openapi.json has no GET paths")
        return 1
    rng = random.Random(a.seed)
    sample = rng.sample(gets, min(a.sample, len(gets)))
    bad = 0
    for i, path in enumerate(sample):
        if i:
            time.sleep(a.delay)
        values = {**SAMPLES, **PATH_SAMPLES.get(path, {})}
        url = base + re.sub(r"\{([^}]+)\}", lambda m, v=values: v.get(m.group(1), m.group(1)), path)
        code = status(url)
        print(f"{code} GET {path}")
        if code == 429:
            print("::warning::rate limited (429): probe stopped, result inconclusive")
            break
        if code == 404:
            print(f"::error::route not found on the server: GET {path}")
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
