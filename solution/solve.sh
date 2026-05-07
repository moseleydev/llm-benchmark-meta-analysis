#!/bin/bash
set -e

# Oracle solution: copy the known-correct extraction and synthesis output
# to the expected agent output path.

mkdir -p /logs/agent

cp /solution/oracle.json /logs/agent/output.json

echo "Oracle solution written to /logs/agent/output.json"
