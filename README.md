# Workshop Kit Overrides

A workshop organizer can order a standard clay kit or replace its tool. The synthetic substitution keeps the original stand and clay and orders a knife in place of the loop tool.

[Run and verify the demo](#run-and-verify-the-demo)

## Run and verify the demo

Verified on Linux with CPython 3.12.3, pip 24.0, and setuptools 80.9.0. The build interpreter needs setuptools 68 or newer.

Start in the checkout root in Bash. Install a wheel into a temporary environment and run the demo from outside the checkout.

```bash
PROJECT="$(pwd)"
RUN_DIR="$(mktemp -d)"
python3.12 -m pip wheel --no-build-isolation --no-deps --wheel-dir "$RUN_DIR" .
python3.12 -m venv "$RUN_DIR/venv"
. "$RUN_DIR/venv/bin/activate"
python -m pip install --no-index --no-deps "$RUN_DIR"/*.whl
cd "$RUN_DIR"
```

```bash
workshop-kit-overrides "$PROJECT/examples/input.json" > actual.json
diff -u "$PROJECT/examples/expected.json" actual.json
```

## Engineering decision

Comparing optional slots by presence treats an unchanged empty slot as an edit. The command merges the slot map and compares the effective value of each slot. A matching kit can safely refer to the template, while a changed kit records every selected component.

See the [implementation](src/workshop_kit_overrides.py) and the [regression tests](tests/test_cli.py).

## Run the tests

Run the full suite from the same temporary directory with its environment active.

```bash
python -m unittest discover -s "$PROJECT/tests" -v
```
