#!/usr/bin/env bash
# Train one Nox TTS voice with piper1-gpl (pip install piper-tts[train]).
# usage: train_voice.sh NAME ESPEAK_VOICE METADATA.csv AUDIO_DIR EPOCHS
# Warm start: Piper thorsten medium (CC0):
#   https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main/de/de_DE/thorsten/medium
# Nox TTS used: 400 epochs, batch 24, on one RTX 5060 Ti.
set -e
NAME=$1; VOICE=$2; CSV=$3; AUDIO=$4; EPOCHS=${5:-400}
# 6th argument: phoneme type, "japanese" or "pinyin" (Chinese); leave empty for espeak
BASE=${BASE_CKPT:-ckpt/de_thorsten.ckpt}
python -m piper_tts.train fit \
  --data.voice_name "nox_erzaehler_$NAME" --data.csv_path "$CSV" --data.audio_dir "$AUDIO" \
  --model.sample_rate 22050 --data.espeak_voice "$VOICE" ${6:+--data.phoneme_type "$6"} \
  --data.cache_dir "train/$NAME/cache" --data.config_path "train/$NAME/config.json" \
  --data.batch_size 24 --data.num_workers 2 --model.segment_size 16384 \
  --model.warmstart_ckpt "$BASE" --trainer.max_epochs "$EPOCHS" --trainer.default_root_dir "train/$NAME"
CKPT=$(ls train/$NAME/lightning_logs/version_0/checkpoints/*val_mel*.ckpt | head -1)
python -m piper_tts.train.export_onnx --checkpoint "$CKPT" --output-file "out/$NAME.onnx"
cp "train/$NAME/config.json" "out/$NAME.onnx.json"
