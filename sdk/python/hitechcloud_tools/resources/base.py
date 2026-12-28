"""Base resource class"""

import re
from typing import Mapping, Optional
from urllib.parse import quote


class BaseResource:
    """Base class for API resource groups"""

    def __init__(self, http_client):
        self._http = http_client

    @staticmethod
    def _path(template: str, values: Mapping[str, Optional[str]]) -> str:
        """Fill ``{name}`` segments (URL-encoded); an empty optional ``{name?}`` segment is dropped with its slash."""

        def fill(m: "re.Match[str]") -> str:
            name, optional = m.group(2), m.group(3) == "?"
            value = values.get(name)
            if value is None or str(value) == "":
                if optional:
                    return ""
                raise ValueError(f"missing path parameter {name!r} for {template}")
            return m.group(1) + quote(str(value), safe="")

        return re.sub(r"(/)\{([^}?]+)(\??)\}", fill, template)
