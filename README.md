# CSA-DevSecOps
Vulnerable application for DevSecOps Microcredential

The repository was cloned from [https://github.com/erev0s/VAmPI](https://github.com/erev0s/VAmPI)

## Local Execution (Windows PowerShell — No Local Docker Required)

For Lab 2 on Windows Server 2022 / AWS WorkSpaces Pools (Python 3.11 recommended):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

$env:vulnerable="1"
$env:tokentimetolive="60"
$env:VAMPI_HOST="127.0.0.1"
.\.venv\Scripts\python.exe app.py
```

- Initialize database: `http://localhost:5000/createdb`
- Interactive Swagger UI: `http://localhost:5000/swagger`
- Run regression tests (in a second terminal): `.\.venv\Scripts\python.exe -m pytest api_tests.py -v`

> Note: `Dockerfile` is retained for GitHub Actions CI/CD and Azure Container Apps in Labs 1, 3, 4, and 5 (`VAMPI_HOST=0.0.0.0` is set inside the container).
