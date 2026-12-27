"""Native source recordings with VoxCPM2 (Apache 2.0, GPU); the voice is designed from a text description.

usage: make_source_audio_voxcpm.py LANG...   (ko nl pl ru tr; reads corpus/LANG.txt)
env:   NOX_DIR (working folder, default .), LIMIT (sentences, Nox TTS used 500)
Convert the result with convert_voice.py.
"""
import sys, os, soundfile as sf
from voxcpm import VoxCPM
D = os.path.abspath(os.environ.get("NOX_DIR", "."))
NAMES = {"ko":"Korean","nl":"Dutch","pl":"Polish","ru":"Russian","tr":"Turkish"}
LIMIT = int(os.environ.get("LIMIT", "850"))
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cuda")
sr = m.tts_model.sample_rate
for l in sys.argv[1:]:
    desc = f"(A young male native {NAMES[l]} narrator, mid twenties, smooth and lively voice, calm and friendly, natural fluent pacing)"
    lines = [x.strip() for x in open(f"{D}/corpus/{l}.txt", encoding="utf-8") if x.strip()][:LIMIT]
    os.makedirs(f"{D}/data/{l}/src", exist_ok=True)
    open(f"{D}/data/{l}/src.tsv", "w", encoding="utf-8", newline="\n").write("".join(f"{D}/data/{l}/src/{l}_{i:04d}.wav\t{t}\n" for i, t in enumerate(lines)))
    ref = f"{D}/data/{l}/ref.wav"
    if not os.path.exists(ref):
        sf.write(ref, m.generate(text=desc + " ".join(lines[:3]), cfg_value=2.0, inference_timesteps=10), sr)
    for i, t in enumerate(lines):
        out = f"{D}/data/{l}/src/{l}_{i:04d}.wav"
        if os.path.exists(out) and os.path.getsize(out) > 1000: continue
        try: w = m.generate(text=desc + t, reference_wav_path=ref, cfg_value=2.0, inference_timesteps=10)
        except Exception as e: print("skip", out, e, flush=True); continue
        sf.write(out, w, sr)
        if i % 50 == 0: print(l, i, flush=True)
    print(l, "fertig", flush=True)
