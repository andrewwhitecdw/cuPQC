#!/usr/bin/env bash
set -euo pipefail

f=applications/merkle_proof_poseidon2_bb/merkle_proof.cu
body=$(awk '/__global__ void generate_final_tree_kernel/,/^}/' "$f")

if echo "$body" | grep -q 'HASH hash;'; then
    echo "ERROR: generate_final_tree_kernel uses uninitialized HASH hash;"
    exit 1
fi

echo "$body" | grep -q 'HASH hash{};' || { echo "ERROR: generate_final_tree_kernel should use HASH hash{};"; exit 1; }

