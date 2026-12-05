"""cut basis R_n(x+i0) for n <= 14 (L = 11-14 MILP; research/15). Same grid as cut_basis.npz."""
import time, numpy as np
from multiprocessing import Pool
import cut_count as cc
def job(x):
    r, loss, dps = cc.cut_R(-x, 14); return [complex(v) for v in r], loss, dps
if __name__ == "__main__":
    xs = cc.load_basis()[0]; t0 = time.time()
    with Pool(12) as p: out = p.map(job, list(xs), chunksize=8)
    R = np.array([o[0] for o in out]); loss = np.array([o[1] for o in out]); dps = np.array([o[2] for o in out])
    print(f"done {len(xs)} pts, min(dps-loss)={(dps-loss).min():.1f}, t={time.time()-t0:.0f}s", flush=True)
    np.savez("cut_basis14.npz", xs=xs, R=R, loss=loss, dps=dps)
