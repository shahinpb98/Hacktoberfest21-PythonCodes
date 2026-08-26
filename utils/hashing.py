"""Small hashing helpers used by the blockchain examples."""

import hashlib
import json
from typing import Any, Union


def sha256_hex(value: Union[str, bytes]) -> str:
    """Return the SHA-256 hexadecimal digest of a string or bytes."""
    encoded = value.encode() if isinstance(value, str) else value
    return hashlib.sha256(encoded).hexdigest()


def sha256_json_hex(obj: Any) -> str:
    """Hash a JSON-serializable object using sorted keys."""
    return sha256_hex(json.dumps(obj, sort_keys=True).encode())


def proof_hash(proof: int, prev_proof: int, prev_hash: str) -> str:
    """Hash the values used by the blockchain proof of work."""
    return sha256_hex(f"{proof}{prev_proof}{prev_hash}")
