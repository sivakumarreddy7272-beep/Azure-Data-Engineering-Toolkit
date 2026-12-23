from dataclasses import dataclass
from typing import Any, Iterable, List, Tuple


@dataclass(frozen=True)
class QualityReport:
    passed: bool
    errors: Tuple[str, ...]

    def to_dict(self) -> dict:
        return {"passed": self.passed, "errors": list(self.errors)}


def validate_dataframe(
    dataframe: Any,
    required_columns: Iterable[str] = (),
    non_null_columns: Iterable[str] = (),
    unique_key: Iterable[str] = (),
) -> QualityReport:
    """Validate a pandas-like DataFrame without modifying its contents."""
    errors: List[str] = []
    columns = set(dataframe.columns)

    missing = sorted(set(required_columns) - columns)
    if missing:
        errors.append(f"Missing required columns: {missing}")

    null_cols = [c for c in non_null_columns if c in columns]
    for column in null_cols:
        count = int(dataframe[column].isna().sum())
        if count:
            errors.append(f"Column '{column}' contains {count} null value(s)")

    key_cols = list(unique_key)
    if key_cols:
        missing_keys = sorted(set(key_cols) - columns)
        if missing_keys:
            errors.append(f"Missing unique-key columns: {missing_keys}")
        else:
            duplicates = int(dataframe.duplicated(subset=key_cols).sum())
            if duplicates:
                errors.append(f"Unique key {key_cols} has {duplicates} duplicate row(s)")

    return QualityReport(passed=not errors, errors=tuple(errors))
