"""
EvoMap Utilities — Helper functions for the SDK.
"""
import hashlib
import json
import time
from typing import Dict, Any, Optional, List


def generate_signature(data: Any) -> str:
    """Generate SHA-256 hash of data."""
    data_str = json.dumps(data, sort_keys=True, default=str)
    return hashlib.sha256(data_str.encode()).hexdigest()


def timestamp() -> str:
    """ISO 8601 timestamp."""
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()


def format_tokens(n: int) -> str:
    """Human-readable token count."""
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    elif n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def merge_genes(base: Dict, override: Dict) -> Dict:
    """Deep merge two gene dictionaries."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_genes(result[key], value)
        else:
            result[key] = value
    return result


def validate_gene_id(gene_id: str) -> bool:
    """Validate gene ID format (UUID v4)."""
    import re
    pattern = r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"
    return bool(re.match(pattern, gene_id.lower()))
