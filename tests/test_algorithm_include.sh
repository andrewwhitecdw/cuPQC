#!/usr/bin/env bash
set -euo pipefail

if grep -q 'std::min' examples/hash/example_merkle.cu && ! grep -q '#include <algorithm>' examples/hash/example_merkle.cu; then
    echo "ERROR: examples/hash/example_merkle.cu uses std::min but lacks #include <algorithm>"
    exit 1
fi

echo "OK: example_merkle.cu includes <algorithm> for std::min"
