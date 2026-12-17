from typing import Final

from ._binding import language as language

HIGHLIGHTS_QUERY: Final[str | None]
"""The syntax highlighting query for this grammar."""

INJECTIONS_QUERY: Final[str | None]
"""The language injection query for this grammar."""

LOCALS_QUERY: Final[str | None]
"""The local variable query for this grammar."""

TAGS_QUERY: Final[str | None]
"""The symbol tagging query for this grammar."""
