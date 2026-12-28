<?php

namespace HiTechCloud\Tools\Resources;

class BaseResource
{
    protected $http;
    public function __construct($httpClient) { $this->http = $httpClient; }

    /**
     * Fill {name} segments of a route template (URL-encoded); an empty optional {name?} segment is dropped.
     *
     * @param array<string, string|int|null> $values
     */
    protected function path(string $template, array $values): string
    {
        return (string) preg_replace_callback('#/\{([^}?]+)(\??)\}#', function (array $m) use ($template, $values): string {
            $value = $values[$m[1]] ?? null;
            if ($value === null || (string) $value === '') {
                if ($m[2] === '?') {
                    return '';
                }
                throw new \InvalidArgumentException("missing path parameter '{$m[1]}' for {$template}");
            }
            return '/' . rawurlencode((string) $value);
        }, $template);
    }
}
