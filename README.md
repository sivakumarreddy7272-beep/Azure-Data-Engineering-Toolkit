# Azure Data Engineering Toolkit

Reusable Python utilities and examples for building reliable data engineering pipelines.

## What's included

- Configurable data-quality checks for required columns, nulls, and duplicate keys
- Incremental-load watermark helpers
- Unit tests with `pytest`
- GitHub Actions workflow for automated tests

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Example

```python
import pandas as pd
from azure_data_toolkit.quality import validate_dataframe

df = pd.DataFrame({"customer_id": [1, 2], "name": ["Asha", "Ravi"]})
report = validate_dataframe(
    df,
    required_columns=["customer_id", "name"],
    non_null_columns=["customer_id"],
    unique_key=["customer_id"],
)
print(report)
```

## Project status

This is an initial community starter project. Contributions, bug reports, and practical examples are welcome. Features should be tested and documented before release.

## Roadmap

- Add PySpark equivalents for quality checks
- Add Delta Lake merge examples
- Add Azure Data Factory orchestration examples
- Add schema-drift validation
- Add integration tests against supported runtimes

## License

MIT. See [LICENSE](LICENSE).
