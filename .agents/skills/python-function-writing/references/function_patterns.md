# Function Patterns

Use these patterns as examples, not rigid templates. Match the surrounding codebase when it already has established conventions.

## Small Pure Function

```python
def normalize_username(raw_username: str) -> str:
    """Return a normalized username for storage and comparison."""
    return raw_username.strip().lower()
```

Use for straightforward transformations with no side effects.

## Validation Plus Transformation

```python
def parse_retry_count(raw_value: str) -> int:
    """Convert a retry count string to a non-negative integer."""
    if raw_value is None:
        raise ValueError("retry count is required")

    cleaned_value = raw_value.strip()
    if not cleaned_value:
        raise ValueError("retry count cannot be empty")

    retry_count = int(cleaned_value)
    if retry_count < 0:
        raise ValueError("retry count cannot be negative")

    return retry_count
```

Use guard clauses to reject invalid inputs early.

## Narrow Try/Except

```python
import json
from pathlib import Path


def load_json_file(file_path: Path) -> dict:
    """Load and return JSON content from a file."""
    try:
        raw_text = file_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise OSError(f"failed to read JSON file: {file_path}") from exc

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in file: {file_path}") from exc
```

Separate file-read failures from parse failures so callers get accurate context.

## Orchestration Function

```python
def build_report_row(order: dict) -> dict:
    """Create a normalized report row from a raw order payload."""
    order_id = extract_order_id(order)
    customer_name = extract_customer_name(order)
    total_amount = calculate_order_total(order)

    return {
        "order_id": order_id,
        "customer_name": customer_name,
        "total_amount": total_amount,
    }
```

Use a top-level orchestration function to coordinate small helpers rather than stacking complex logic in one place.

## Boundary Function

```python
import logging

logger = logging.getLogger(__name__)


def sync_customer_record(api_client, customer_id: str) -> bool:
    """Sync one customer record and return whether the sync succeeded."""
    try:
        customer_payload = api_client.fetch_customer(customer_id)
        normalized_customer = normalize_customer_payload(customer_payload)
        api_client.save_customer(normalized_customer)
        return True
    except ApiClientError as exc:
        logger.warning("customer sync failed for %s: %s", customer_id, exc)
        return False
```

Use broader exception handling at system boundaries where the function must convert failure into a stable outcome.

## Review Checklist

- Does the function do one job?
- Are parameter and variable names specific?
- Is the return value consistent?
- Are invalid inputs handled intentionally?
- Is exception handling narrow and meaningful?
- Would one or two helper functions improve readability?
- Does the docstring explain what the code cannot say clearly on its own?
