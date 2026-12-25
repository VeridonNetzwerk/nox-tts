"""Render English source recordings with Kokoro-82M (Apache 2.0, pip install kokoro soundfile).

usage: make_source_audio_kokoro.py LIST.tsv LANGCODE VOICE
LIST.tsv lines: out.wav<TAB>text
Nox TTS used: American  a am_michael, British  b bm_george, speed 1.1
"""
import sys, os, time, numpy as np, soundfile as sf
from kokoro import KPipeline
lst, lang, voice = sys.argv[1:4]
p = KPipeline(lang_code=lang, repo_id="hexgrad/Kokoro-82M", device="cpu")
n=0; t0=time.time()
for line in open(lst, encoding="utf-8"):
    out, text = line.rstrip("\n").split("\t")
    if os.path.exists(out): continue
    os.makedirs(os.path.dirname(out), exist_ok=True)
    a = [r.audio.numpy() for r in p(text, voice=voice, speed=float(os.environ.get("SPEED","1.1")))]
    sf.write(out, np.concatenate(a), 24000); n+=1
    if n%100==0: print(n, f"{time.time()-t0:.0f}s", flush=True)
print("fertig", n, f"{time.time()-t0:.0f}s")
