"""Convert recordings into the Erzaehler voice with Seed-VC (https://github.com/Plachtaa/seed-vc, GPL 3.0).

usage: convert_voice.py SEEDVC_DIR SRC_DIR OUT_DIR reference/erzaehler_reference.wav [steps]
env:   VC_CKPT, VC_CFG  (optional fine-tuned checkpoint and its config)
Nox TTS fine-tuned Seed-VC (whisper-small, wavenet config) on the German teacher recordings.
"""
import sys, os, glob, argparse
repo, src, out, tgt = [os.path.abspath(p) for p in sys.argv[1:5]]
steps = int(sys.argv[5]) if len(sys.argv) > 5 else 30
sys.path.insert(0, repo); os.chdir(repo)
import inference
os.makedirs(out, exist_ok=True)
tname = os.path.basename(tgt).split(".")[0]
for f in sorted(glob.glob(os.path.join(src, "*.wav"))):
    name = os.path.basename(f).split(".")[0]; dst = os.path.join(out, name + ".wav")
    if os.path.exists(dst): continue
    a = argparse.Namespace(source=f, target=tgt, output=out, diffusion_steps=steps, length_adjust=1.0,
        inference_cfg_rate=0.7, f0_condition=False, auto_f0_adjust=False, semi_tone_shift=0,
        checkpoint=os.environ.get("VC_CKPT"), config=os.environ.get("VC_CFG"), fp16=True)
    try: inference.main(a)
    except Exception as e: print("skip", f, e, flush=True); continue
    os.replace(os.path.join(out, f"vc_{name}_{tname}_1.0_{steps}_0.7.wav"), dst)
