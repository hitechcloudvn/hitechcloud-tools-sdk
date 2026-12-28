package vn.hitechcloud.tools;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Fills {name} segments of a route template (URL-encoded); an empty optional {name?} segment is dropped. */
public final class PathTemplate {
    private static final Pattern PARAM = Pattern.compile("/\\{([^}?]+)(\\??)\\}");

    private PathTemplate() {}

    public static String expand(String template, Map<String, String> values) {
        Matcher m = PARAM.matcher(template);
        StringBuilder out = new StringBuilder();
        while (m.find()) {
            String value = values.get(m.group(1));
            String rep;
            if (value == null || value.isEmpty()) {
                if (!"?".equals(m.group(2))) {
                    throw new IllegalArgumentException("missing path parameter '" + m.group(1) + "' for " + template);
                }
                rep = "";
            } else {
                rep = "/" + URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
            }
            m.appendReplacement(out, Matcher.quoteReplacement(rep));
        }
        m.appendTail(out);
        return out.toString();
    }
}
