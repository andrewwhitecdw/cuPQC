#!/usr/bin/env python3
"""Regression test for example field-prime choices.

CUDA hash examples that instantiate a hash for a particular field must
reduce any sample field-element inputs with that field's prime. Using the
wrong prime produces invalid field elements for the chosen hash.
"""
import re
from pathlib import Path

FIELD_HASH_TO_PRIME = {
    "POSEIDON2_KB": "KoalaBearPrime",
    "POSEIDON2_BB": "BabyBearPrime",
}


def test_poseidon2_koalabear_uses_koalabear_prime():
    src_path = (
        Path(__file__).resolve().parent.parent
        / "examples"
        / "hash"
        / "example_poseidon2.cu"
    )
    assert src_path.exists(), f"{src_path} not found"
    src = src_path.read_text()

    match = re.search(r"using\s+HASH\s*=\s*decltype\(\s*(POSEIDON2_\w+)\(\)", src)
    assert match, "Could not find HASH alias"
    hash_name = match.group(1)

    expected_prime = None
    for prefix, prime in FIELD_HASH_TO_PRIME.items():
        if hash_name.startswith(prefix):
            expected_prime = prime
            break
    assert expected_prime, f"Unknown hash field {hash_name}"

    assert expected_prime in src, (
        f"{src_path} uses {hash_name} but does not reduce inputs with {expected_prime}"
    )

    for prefix, prime in FIELD_HASH_TO_PRIME.items():
        if prime != expected_prime and prime in src:
            raise AssertionError(
                f"{src_path} uses {hash_name} but contains the wrong prime {prime}"
            )

