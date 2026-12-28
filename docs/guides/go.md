# Go guide

> **English** | [Tiếng Việt](go.vi.md)

---

## Install

`go get github.com/hitechcloudvn/hitechcloud-tools-sdk/sdk/go/v2@v2.0.0` (package `hitechcloudtools`)

## Usage

```go
// Basic usage example for HiTechCloud Tools Go SDK / Ví dụ sử dụng cơ bản với HiTechCloud Tools Go SDK
//
// Set your API key: / Đặt API key của bạn:
//
//	export HITECHCLOUD_TOOLS_API_KEY=your-api-key
package main

import (
	"fmt"
	"log"
	"os"

	"github.com/hitechcloudvn/hitechcloud-tools-sdk/sdk/go/v2/hitechcloudtools"
)

func main() {
	client := hitechcloudtools.NewClient(os.Getenv("HITECHCLOUD_TOOLS_API_KEY"))

	// GeoIP lookup: GET /api/geoip/lookup/{ip} / Tra cứu GeoIP
	result, err := client.MangAndHaTang.GeoipLookupByIp("8.8.8.8", nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(result)

	// Domain WHOIS: GET /api/domain/whois/{domain} / WHOIS tên miền
	whois, err := client.TenMienAndSsl.DomainWhoisByDomain("hitechcloud.vn", nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(whois)
}
```

Path parameters are positional arguments; query (GET) or body (POST) parameters go last. Every method: [api-reference.md](../api-reference.md).
