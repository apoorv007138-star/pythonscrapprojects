# Python Virtual Environments

Virtual environments keep project dependencies isolated.

Create one with:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Install packages with `python -m pip install package-name`. When finished, run `deactivate`.
