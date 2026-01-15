import glob
import math

def shard_features(worker_id, worker_count):
    feats = sorted(glob.glob("features/*.feature"))
    return [f for i, f in enumerate(feats) if i % worker_count == worker_id]