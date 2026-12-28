"use strict";

const fs = require("fs");
const path = require("path");
const { HiTechCloudTools } = require("../src/client");
const { expandPath } = require("../src/http-client");

describe("generated routes", () => {
  test("resources call exactly the routes in openapi.json", () => {
    const spec = JSON.parse(fs.readFileSync(path.join(__dirname, "../../../openapi.json"), "utf8"));
    const expected = new Set();
    for (const [p, ops] of Object.entries(spec.paths)) for (const m of Object.keys(ops)) expected.add(`${m.toUpperCase()} ${p}`);
    const found = new Set();
    const dir = path.join(__dirname, "../src/resources");
    for (const f of fs.readdirSync(dir)) {
      for (const m of fs.readFileSync(path.join(dir, f), "utf8").matchAll(/\/\*\* (GET|POST) (\/api\/\S+)/g)) {
        found.add(`${m[1]} ${m[2].replace("?}", "}")}`);
      }
    }
    expect([...found].sort()).toEqual([...expected].sort());
  });

  test("path parameters are filled and encoded", async () => {
    const client = new HiTechCloudTools({ apiKey: "test" });
    const calls = [];
    client._http.get = async (p, q) => calls.push(["GET", p, q]);
    client._http.post = async (p, d) => calls.push(["POST", p, d]);
    await client.qr_and_thanh_toan.banksByCode("970436");
    await client.mang_and_ha_tang.geoipLookupByIp(undefined, { lang: "vi" });
    await client.ten_mien_and_ssl.domainWhoisByDomain("a b/c");
    await client.thoi_gian_and_lich.convertToLunar({ date: "2026-01-01" });
    expect(calls).toEqual([
      ["GET", "/api/banks/970436", undefined],
      ["GET", "/api/geoip/lookup", { lang: "vi" }],
      ["GET", "/api/domain/whois/a%20b%2Fc", undefined],
      ["POST", "/api/convert-to-lunar", { date: "2026-01-01" }],
    ]);
    expect(() => expandPath("/api/banks/{code}", {})).toThrow();
  });
});
