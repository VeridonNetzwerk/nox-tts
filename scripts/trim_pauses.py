# usage: trim.py DIR  - cap pauses in every wav (ends 50 ms, inside 160 ms); marks done files
import sys, os, glob, numpy as np, soundfile as sf
def trim(x, sr):
    h = sr // 100
    n = len(x) // h
    if n < 10: return x
    rms = np.sqrt((x[:n*h].reshape(n, h) ** 2).mean(1))
    loud = rms > 0.04 * np.percentile(rms, 95)
    idx = np.where(loud)[0]
    if not len(idx): return x
    keep = np.zeros(n, bool); a, b = idx[0], idx[-1]
    keep[max(0, a-5):min(n, b+6)] = True
    i = a
    while i <= b:
        if not loud[i]:
            j = i
            while not loud[j]: j += 1
            if j - i > 16: keep[i+8:j-8] = False
            i = j
        else: i += 1
    y = x[:n*h].reshape(n, h)[keep].ravel()
    return y
if __name__ == "__main__":
    d = sys.argv[1]; mark = os.path.join(d, ".trimmed")
    done = set(open(mark).read().split()) if os.path.exists(mark) else set()
    cut = tot = 0
    for f in sorted(glob.glob(os.path.join(d, "*.wav"))):
        n = os.path.basename(f)
        if n in done: continue
        x, sr = sf.read(f, dtype="float32"); y = trim(x, sr)
        sf.write(f, y, sr); tot += len(x)/sr; cut += (len(x)-len(y))/sr
        with open(mark, "a") as m: m.write(n + "\n")
    print(f"gekuerzt {cut:.0f}s von {tot:.0f}s")
