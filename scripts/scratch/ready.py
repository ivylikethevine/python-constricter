"""Say whether the working tree is ready to commit and push, by CI's lint jobs run whole.

  local/.venv/bin/python -u -m scripts.scratch.ready

Every `run:` step of `ci.yml`'s Lint and Docs jobs and of `security.yml`'s Workflow audit, as
`tests/ci_local.py` reads them from the workflows, at once (a step whose tool isn't installed here
is a `skip`, and not verified); then, for what this machine alone fails and what the steps don't
see:

- a step that fails where worker processes can't start (a sandbox denying Python's fork server its
  socket) runs again in one process: flake8 with `-j 1`, `reuse lint` with `--no-multiprocessing`;
- `uv lock --check`, which a user's own uv settings can fail (`exclude-newer`), runs again with
  `--no-config`, reading neither those nor the project's `[tool.uv]`, which holds nothing a
  resolution reads (its cache folder is given on the command line instead);
- the Docs steps that take `git ls-files '*.md'` run again over the Markdown files git doesn't
  track yet, which that list leaves out.

One line a step, then each failure's output in full, then one verdict: `READY` (exit 0) when every
step passed as written or run again so, else `NOT READY` (exit 1) naming the steps. It runs no
test: `scripts/scratch/forked_tests.py --cov` is the tests' gate. About a minute on 16CPU/60GB.
"""

import sys
from concurrent.futures import ThreadPoolExecutor
from typing import Final, NamedTuple

from tests import ci_local

_JOBS: Final = ("lint", "docs", "workflows")
_TRACKED: Final = "git ls-files -z '*.md' | xargs -0 "
_UNTRACKED: Final = "git ls-files -z --others --exclude-standard '*.md' | xargs -0 --no-run-if-empty "
# A step's start, and what stands in its place where this machine fails it as written.
_ALONE: Final = (
    ("flake8 ", "flake8 -j 1 "),
    ("reuse lint", "reuse --no-multiprocessing lint"),
    ("uv lock --check", "uv lock --check --no-config --cache-dir local/.uv-cache"),
)
_OK: Final = "ok"
_AGAIN: Final = "ok again"
_SKIP: Final = "skip"
_FAIL: Final = "FAIL"


class Checked(NamedTuple):
    """One step: how it went as written, and run again where this machine failed it (`None`: not)."""

    written: ci_local.Outcome
    again: ci_local.Outcome | None

    @property
    def last(self) -> ci_local.Outcome:
        """The outcome that decides it."""
        return self.written if self.again is None else self.again

    @property
    def word(self) -> str:
        """How it ended, in a word."""
        if self.last.status is None:
            return _SKIP
        if self.last.status:
            return _FAIL
        return _OK if self.again is None else _AGAIN


def _label(step: ci_local.Step) -> str:
    return f"{step.job}: {step.command.splitlines()[0]}"


def _alone(step: ci_local.Step) -> ci_local.Step | None:
    """Give the step as this machine can run it, if it's one of those it fails as written."""
    start: str
    instead: str
    for start, instead in _ALONE:
        if step.command.startswith(start):
            return step._replace(command=instead + step.command[len(start) :])
    return None


def _check(step: ci_local.Step) -> Checked:
    written: ci_local.Outcome = ci_local._run(step)  # noqa: SLF001  the runner's own way to run a step
    alone: ci_local.Step | None = _alone(step)
    if written.status and alone is not None:
        return Checked(written, ci_local._run(alone))  # noqa: SLF001
    return Checked(written, None)


def main() -> int:
    """Run the steps, print each one's line and the verdict.

    Returns:
      0 when the tree is ready, else 1.

    """
    steps: list[ci_local.Step] = ci_local.steps(_JOBS)
    steps += [
        step._replace(command=_UNTRACKED + step.command[len(_TRACKED) :])
        for step in steps
        if step.command.startswith(_TRACKED)
    ]
    pool: ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(steps)) as pool:
        checked: list[Checked] = list(pool.map(_check, steps))
    each: Checked
    for each in checked:
        ran: str = "" if each.again is None else f"  [{each.again.step.command}]"
        print(f"{each.word:<9} {each.last.seconds:6.1f}s  {_label(each.written.step)}{ran}")
    failed: list[Checked] = [each for each in checked if each.word == _FAIL]
    for each in failed:
        print(f"\n===== {_label(each.last.step)} (exit {each.last.status})\n{each.last.output}")
        if each.again is not None:
            print(f"----- as written (exit {each.written.status})\n{each.written.output}")
    again: int = sum(each.word == _AGAIN for each in checked)
    skipped: int = sum(each.word == _SKIP for each in checked)
    print()
    if failed:
        print(f"NOT READY: {len(failed)} of {len(checked)} steps failed:")
        for each in failed:
            print(f"  {_label(each.written.step)}")
        return 1
    print(
        f"READY: {len(checked)} steps, {again} of them passing only run again as bracketed, "
        f"{skipped} skipped.",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
