"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (enrich lane)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# The V1 release stores the intensity channels as text tables inside one ZIP.
# The table reader enumerates them from the archive, without a cached file list.
import hashlib, zipfile
from collections import Counter
archive = os.path.join(src, 'data.zip')
with open(archive, 'rb') as stream:
    if hashlib.file_digest(stream, 'sha256').hexdigest() != '59cda0a27b934ecee3a3149a8d88fa34653c24e2b54213cdc7b94b593d4cd8dc':
        raise ValueError('Expected Mendeley Data p74nyzt979 V1 data.zip')
with zipfile.ZipFile(archive) as source_zip:
    extensions = Counter(name.rsplit('.', 1)[-1].lower() for name in source_zip.namelist()
                         if name.startswith('data/') and not name.endswith('/'))
meas = {'recordings': [], 'participants': [], 'exts': dict(extensions)}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
