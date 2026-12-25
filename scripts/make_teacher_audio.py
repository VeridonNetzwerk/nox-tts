"""Render the teacher recordings with VoxCPM2 (GPU).

usage: make_teacher_audio.py LIST.tsv REF.wav "REF transcript" "voice description"
LIST.tsv lines: out.wav<TAB>text
Nox TTS German: description "A young male German documentary narrator, mid twenties,
smooth and lively voice, calm and gentle, natural pacing, standard German",
reference reference/erzaehler_reference.wav
"""
import sys, os, time, soundfile as sf, torch
from voxcpm import VoxCPM
lst, ref, reftxt, desc = sys.argv[1:5]
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cuda")
sr = m.tts_model.sample_rate
items = [l.rstrip("\n").split("\t") for l in open(lst, encoding="utf-8") if "\t" in l]
done = 0; t0 = time.time()
for out, text in items:
    if os.path.exists(out) and os.path.getsize(out) > 1000: continue
    os.makedirs(os.path.dirname(out), exist_ok=True)
    try:
        w = m.generate(text=f"({desc}){text}", reference_wav_path=ref, cfg_value=2.0, inference_timesteps=10)
    except Exception as e:
        print("skip", out, e, flush=True); continue
    sf.write(out, w, sr); done += 1
    if done % 20 == 0: print(done, f"{time.time()-t0:.0f}s", flush=True)
print("fertig", done, f"{time.time()-t0:.0f}s", flush=True)
