"""What the `--infer-with` tests check a source with: hints from a stand-in type checker."""

import ast
import textwrap
from typing import Final, TypeAlias

from constricter import Checks, Offence, check_source
from constricter.fix.core.known import Guarded, Hints, Outside

PYREFLY: Final = "pyrefly"
TY: Final = "ty"
CHECKER: Final = "basedpyright"
AGREED_BY_THREE: Final = "ty's inferred type, which 3 type checkers agree on"
DEFAULT: Final = Checks()
Fixes: TypeAlias = list[tuple[str, str | None, bool]]


def checked(
    source: str,
    hinted: dict[str, str],
    checks: Checks = DEFAULT,
    checking: tuple[str, ...] = (),
) -> list[Offence]:
    """Check `source`, the checker hinting each name's every binding as `hinted` says.

    `checking`: the classes the index says it imports for type checking alone.

    Returns:
      The offences.

    """
    text: str = textwrap.dedent(source)
    types: dict[tuple[int, int], str] = {
        (node.lineno, node.end_col_offset or 0): hinted[node.id]
        for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and node.id in hinted
    }
    own: dict[str, Guarded] = {name: Guarded(("shapes", name), None) for name in checking}
    return check_source(text, checks=checks, outside=Outside(hints=(Hints(CHECKER, types),), checking=own))


def hinted_fixes(source: str, hinted: dict[str, str]) -> Fixes:
    """Check `source` with hints.

    Returns:
      Each offence's name, fix and whether it's a guess.

    """
    return [(o.name, o.fix, o.unsafe) for o in checked(source, hinted)]
