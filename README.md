# DataInsight AI

A transparent exploratory data analysis workspace for CSV tables. It automatically profiles data types, missing values, numeric distributions, correlations and grouped aggregates.

Version 0.1.0 · Python · FastAPI · local browser dashboard · CLI

## Quick start on Windows
Python 3.11; CPU only. No AI model download is needed.

Double-click `run_windows.bat` and open http://127.0.0.1:8015, or from PowerShell in this repository:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.api:app --host 127.0.0.1 --port 8015
```
On Linux/macOS, substitute python3 and .venv/bin/python.

### RTX 4050
This project uses CPU by design and does not require CUDA.


## Use the application

Upload UTF-8 comma-separated CSV, optionally supply exact group and numeric measure column names, or click Try sample. Examine column profiles, histograms, frequency bars, pairwise Pearson coefficients, group means/sums, and a data preview. Export the report to JSON.

## CLI / reproducible example

Activate your virtual environment or replace python with its executable.
```text
python -m app.cli demo/sales.csv --group channel --measure revenue --out demo/report.json
```

## Actual example results

Actual run on 90 synthetic sales rows found 9 missing cells. The strongest numeric association was revenue/cost, Pearson r=0.95546 (90 pairs), followed by orders/revenue r=0.87460. See demo/report.json. The data are generated examples, not real sales.

## Architecture and methods

```mermaid
flowchart LR
  A[Local input / sample] --> B[Web UI / CLI]
  B --> C[Validation and processing]
  C --> D[Analysis or inference]
  D --> E[Structured report]
  E --> F[Dashboard / JSON export]
```

Read CSV with Pandas as text, strip whitespace, treat empty fields as missing, classify columns as numeric only when every nonempty value parses as finite numeric. Compute mean, median, population standard deviation, min, max and quartiles, adaptive histograms; categorical top values; Pearson r using complete pairs with at least three observations; up to 30 grouped aggregations. The dashboard renders charts with CSS and tables. No generative or predictive model is involved.

- app/core.py — processing and validation
- app/api.py — FastAPI endpoints
- app/cli.py — command-line entry point
- static/ — frontend HTML, CSS and JavaScript
- demo/ — original fixtures and generated reports
- tests/ — automated tests
- docs/ — Russian project description and Arabic GitHub setup

## API

Open http://127.0.0.1:8015/docs. POST /api/profile multipart file, optional group and measure; GET /api/demo profiles the included sales fixture.

## Testing

```text
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

7 automated core/API tests passed on Linux with Python 3.12. JavaScript syntax checked with Node. The browser UI was not visually verified because the environment's Chromium executable is unavailable. Windows and GPU execution were not verified. The GitHub Actions workflow is supplied but has not yet run on GitHub.

## Scope and limitations

8 MiB, 50,000 rows, 80 columns. No Excel import, automatic causal inference, or data cleaning writes. Mixed-type numeric strings are treated as categorical; missing values are not imputed. Correlation is not causation.

This is an initial local research/engineering application, not a production hosted service. Keep it bound to 127.0.0.1 and process only trusted, authorized inputs. Do not publish private documents, media, model checkpoints or personal data. No authentication or production request isolation is provided.

## License

MIT for original code. Dependencies and external models/checkpoints retain their own licenses.
