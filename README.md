# waterwatch

> Summarize water-meter readings and flag unusually large daily changes.

![waterwatch workflow](assets/flow.svg)

## Why it exists

Summarize water-meter readings and flag unusually large daily changes. The tool reads a local CSV file, validates the required columns and produces a machine-readable JSON report. Your data stays on your computer.

## Features

- Standard-library only; no third-party packages.
- Clear errors for missing columns and invalid values.
- JSON output for further processing, with optional file export.
- Repeatable unit test and a small sample dataset.

## Requirements

- Python 3.9 or newer.

## Run

```bash
python3 main.py sample.csv
python3 main.py sample.csv --output report.json
python3 -m unittest discover -s tests -v
```

## Input format

Required CSV columns: `date,reading_m3`.

Example:

```csv
date,reading_m3
2026-01-01,10
2026-01-02,11
2026-01-03,15
```

## Project layout

```text
main.py
sample.csv
tests/test_main.py
assets/flow.svg
LICENSE
```

## Design notes

The program does not modify the source CSV. Invalid numeric values, dates and domain-specific constraints stop the run with a non-zero exit code rather than silently producing a misleading report.

## Contributing

Issues and focused pull requests are welcome. Please include a test for every behaviour change.

## License

MIT. See [LICENSE](LICENSE).
