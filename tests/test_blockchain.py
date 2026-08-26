import hashlib
import json

import pytest

from conftest import load_script

pytest.importorskip("flask")
pytest.importorskip("requests")

blockchain_main = load_script("blockchain_main.py")


@pytest.fixture
def chain():
    return blockchain_main.Blockchain()


def test_new_blockchain_starts_with_a_genesis_block(chain):
    assert len(chain.blocks) == 1

    genesis = chain.blocks[0]
    assert genesis["index"] == 1
    assert genesis["proof"] == 1
    assert genesis["prev_hash"] == "0"
    assert genesis["transactions"] == []


def test_create_block_appends_and_increments_the_index(chain):
    block = chain.create_block(proof=12, prev_hash="abc")

    assert block["index"] == 2
    assert block["proof"] == 12
    assert block["prev_hash"] == "abc"
    assert chain.blocks[-1] is block


def test_create_block_flushes_pending_transactions(chain):
    chain.transactions.append({"originator": "a", "beneficiary": "b", "amount": 1})

    block = chain.create_block(proof=2, prev_hash="abc")

    assert block["transactions"] == [{"originator": "a", "beneficiary": "b", "amount": 1}]
    assert chain.transactions == []


def test_get_prev_block_returns_the_last_block(chain):
    block = chain.create_block(proof=2, prev_hash="abc")
    assert chain.get_prev_block() is block


def test_hash_matches_the_sha256_of_the_sorted_json(chain):
    block = chain.blocks[0]

    expected = hashlib.sha256(json.dumps(block, sort_keys=True).encode()).hexdigest()

    assert chain.hash(block) == expected


def test_hash_is_stable_regardless_of_key_order(chain):
    block = {"index": 1, "proof": 1}
    reordered = {"proof": 1, "index": 1}

    assert chain.hash(block) == chain.hash(reordered)


def test_proof_of_work_returns_a_proof_with_four_leading_zeroes(chain):
    prev_proof, prev_hash = 1, "0"

    proof = chain.proof_of_work(prev_proof, prev_hash)

    digest = hashlib.sha256(f"{proof}{prev_proof}{prev_hash}".encode()).hexdigest()
    assert digest[:4] == "0000"


def test_is_chain_valid_accepts_a_mined_chain(chain):
    prev_block = chain.get_prev_block()
    prev_hash = chain.hash(prev_block)
    proof = chain.proof_of_work(prev_block["proof"], prev_hash)
    chain.create_block(proof, prev_hash)

    assert chain.is_chain_valid(chain.blocks) is True


def test_is_chain_valid_rejects_a_broken_link(chain):
    prev_block = chain.get_prev_block()
    prev_hash = chain.hash(prev_block)
    proof = chain.proof_of_work(prev_block["proof"], prev_hash)
    chain.create_block(proof, prev_hash)

    chain.blocks[1]["prev_hash"] = "tampered"

    assert chain.is_chain_valid(chain.blocks) is False


def test_is_chain_valid_rejects_an_invalid_proof_of_work(chain):
    prev_block = chain.get_prev_block()
    chain.create_block(proof=2, prev_hash=chain.hash(prev_block))

    assert chain.is_chain_valid(chain.blocks) is False


def test_is_chain_valid_accepts_a_single_block_chain(chain):
    assert chain.is_chain_valid(chain.blocks) is True


def test_add_node_stores_only_the_netloc(chain):
    chain.add_node("http://127.0.0.1:5001/get_chain")
    chain.add_node("http://127.0.0.1:5001/is_valid")

    assert chain.nodes == {"127.0.0.1:5001"}
