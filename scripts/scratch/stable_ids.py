"""Run a replay tool's `main` with ties between steps broken by their place in the run, not `id()`.

  local/.venv/bin/python -m scripts.scratch.stable_ids MODULE [ARG ...]

`schedule_sim` and `start_order` key steps by `id(step)` and break a tie between two that end at
once by it, so their minutes depend on where each step was allocated. This replaces `id` in every
loaded module named `*schedule_sim`, `*start_order` or `*schedule_solve` with a step's index in what
`read` returned (other objects keep their `id`), then runs MODULE's `main` with the ARGs, which
gives one output for one run however the steps were allocated. Writes nothing.
"""

import builtins
import importlib
import inspect
import sys

_PATCHED = ("schedule_sim", "start_order", "schedule_solve")


def main() -> int:
    """Patch the tools' `id` and `read`, and run MODULE's `main`."""
    target = importlib.import_module(sys.argv[1])
    places: dict[int, int] = {}

    def stable(value: object) -> int:
        return places.get(builtins.id(value), builtins.id(value))

    for name, module in list(sys.modules.items()):
        if module is None or not name.endswith(_PATCHED):
            continue
        module.id = stable
        if hasattr(module, "read") and hasattr(module, "Step"):
            original = module.read

            def read(*args, original=original, **options):
                steps = original(*args, **options)
                places.update({builtins.id(step): index for index, step in enumerate(steps)})
                return steps

            module.read = read
    sys.argv = [sys.argv[1], *sys.argv[2:]]
    takes = bool(inspect.signature(target.main).parameters)
    return target.main(sys.argv[1:]) if takes else target.main() or 0


if __name__ == "__main__":
    sys.exit(main())
