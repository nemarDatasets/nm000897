#!/usr/bin/env bash
# Re-run the BIDS conversion of mendeley_p74nyzt979 from an external directory containing data.zip (converter commit aa4f7f81e7).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at SOURCE_DIR instead of the campaign path
# (./fnirs-bids-20261104/raw/mendeley_p74nyzt979). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id mendeley_p74nyzt979 --source "${SOURCE_DIR:?Set SOURCE_DIR to the external directory containing Mendeley V1 data.zip}" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/mendeley_p74nyzt979.json" --commit aa4f7f81e7
