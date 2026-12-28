package hitechcloudtools

import (
	"net/url"
	"regexp"
)

var pathParam = regexp.MustCompile(`/\{([^}?]+)(\??)\}`)

// expandPath fills {name} segments of a route template (URL-encoded); an empty
// optional {name?} segment is dropped together with its slash. A missing required
// value leaves an empty segment, which the server answers with 404.
func expandPath(template string, values map[string]string) string {
	return pathParam.ReplaceAllStringFunc(template, func(seg string) string {
		m := pathParam.FindStringSubmatch(seg)
		v := values[m[1]]
		if v == "" && m[2] == "?" {
			return ""
		}
		return "/" + url.PathEscape(v)
	})
}
