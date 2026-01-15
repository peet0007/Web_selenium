import subprocess
from tests.sharder import shard_features

def test_behave_features(worker_id, worker_count):
    feats = shard_features(worker_id, worker_count)

    # Only run Behave if this worker owns a shard
    if not feats:
        return

    cmd = "behave " + " ".join(feats)
    result = subprocess.run(cmd, shell=True)
    assert result.returncode == 0
