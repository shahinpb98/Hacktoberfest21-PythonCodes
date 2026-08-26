from utils.hashing import proof_hash, sha256_hex, sha256_json_hex


def test_sha256_helpers():
    assert sha256_hex("hello") == (
        "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    )
    assert sha256_json_hex({"b": 2, "a": 1}) == sha256_json_hex({"a": 1, "b": 2})
    assert proof_hash(2, 1, "abc") == sha256_hex("21abc")
