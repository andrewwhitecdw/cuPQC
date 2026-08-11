#!/usr/bin/env bash
set -euo pipefail

f=applications/merkle_proof_poseidon2_bb/merkle_proof.cu

if grep -q 'std::min' "$f" && ! grep -q '#include <algorithm>' "$f"; then
    echo "ERROR: $f uses std::min but lacks #include <algorithm>"
    exit 1
fi

if grep -q 'std::string' "$f" && ! grep -q '#include <string>' "$f"; then
    echo "ERROR: $f uses std::string but lacks #include <string>"
    exit 1
fi
