package hitechcloudtools

import "testing"

func TestExpandPath(t *testing.T) {
	cases := map[string]string{
		expandPath("/api/banks/{code}", map[string]string{"code": "970436"}):                                               "/api/banks/970436",
		expandPath("/api/geoip/lookup/{ip?}", map[string]string{"ip": ""}):                                                 "/api/geoip/lookup",
		expandPath("/api/geoip/lookup/{ip?}", map[string]string{"ip": "2001:db8::1"}):                                      "/api/geoip/lookup/2001:db8::1",
		expandPath("/api/domain/whois/{domain}", map[string]string{"domain": "a b/c"}):                                     "/api/domain/whois/a%20b%2Fc",
		expandPath("/api/economy/country/{iso}/indicator/{indicator}", map[string]string{"iso": "VN", "indicator": "GDP"}): "/api/economy/country/VN/indicator/GDP",
	}
	for got, want := range cases {
		if got != want {
			t.Errorf("got %s, want %s", got, want)
		}
	}
}
