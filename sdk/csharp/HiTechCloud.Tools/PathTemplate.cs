using System;
using System.Collections.Generic;
using System.Text.RegularExpressions;

namespace HiTechCloud.Tools;

/// <summary>Fills {name} segments of a route template (URL-encoded); an empty optional {name?} segment is dropped.</summary>
public static class PathTemplate
{
    private static readonly Regex Param = new(@"/\{([^}?]+)(\??)\}", RegexOptions.Compiled);

    public static string Expand(string template, IDictionary<string, string?> values)
    {
        return Param.Replace(template, m =>
        {
            values.TryGetValue(m.Groups[1].Value, out var value);
            if (string.IsNullOrEmpty(value))
            {
                if (m.Groups[2].Value == "?") return string.Empty;
                throw new ArgumentException($"missing path parameter '{m.Groups[1].Value}' for {template}");
            }
            return "/" + Uri.EscapeDataString(value);
        });
    }
}
