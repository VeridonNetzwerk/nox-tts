"""Speaker similarity (SpeechBrain ECAPA cosine). usage: similarity.py REF.wav FILE.wav ..."""
import sys, numpy as np, soundfile as sf, torch, torchaudio
from speechbrain.inference.speaker import EncoderClassifier
from speechbrain.utils.fetching import LocalStrategy
spk = EncoderClassifier.from_hparams("speechbrain/spkrec-ecapa-voxceleb", savedir="pretrained/ecapa", local_strategy=LocalStrategy.COPY)
def load(p):
    x, fs = sf.read(p, dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
    return torchaudio.functional.resample(torch.tensor(x), fs, 16000)
def emb(p): return torch.nn.functional.normalize(spk.encode_batch(load(p)[None]).squeeze(), dim=0)
ref = emb(sys.argv[1])
for p in sys.argv[2:]: print(p.replace("\\", "/").split("/")[-1], round(float(ref @ emb(p)), 3))
