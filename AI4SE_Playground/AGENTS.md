# AI4SE Playground

This subproject contains the `playground` Python package and its `unittest` suite:

- `playground/playground/` contains the package implementation. The modules cover shared base abstractions, models, inventory, orders, pricing, events, simulation, and utilities.
- `playground/tests/` contains the package tests.
- `playground/playground/__init__.py` defines the package's public exports; keep those exports consistent when changing the public API.

## Conventions

- Follow the existing Python formatting and use four-space indentation.
- Use type annotations and package-relative imports, consistent with the neighboring modules.
- Keep tests as focused `unittest.TestCase` tests in `tests/test_*.py`.
- Preserve the separation between implementation modules and tests.

## Tests

Run the full package test suite from the repository root in PowerShell:

```powershell
Set-Location "AI4SE_Playground\playground"
..\..\.venv\Scripts\python.exe -m unittest discover -s tests -t .
```

For a focused test module, replace `discover -s tests -t .` with its module name, for example:

```powershell
Set-Location "AI4SE_Playground\playground"
..\..\.venv\Scripts\python.exe -m unittest tests.test_base
```
