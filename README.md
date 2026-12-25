# Nox TTS

Eine kleine, schnelle Vorlesestimme für [Nox](https://github.com/VeridonNetzwerk/Nox), den lokalen KI-Assistenten. Sie läuft komplett offline auf dem Prozessor und braucht keine Grafikkarte.

Die Stimme heißt **Erzähler**: ein junger, ruhiger, freundlicher Sprecher.

| Sprache | Datei | Getestet |
|---|---|---|
| Deutsch (Deutschland) | `de_DE-erzaehler-medium.onnx` | von einem deutschen Muttersprachler gegengehört |

Weitere Sprachen sind geplant. Das Modell liegt unter [Releases](https://github.com/VeridonNetzwerk/nox-tts/releases), eine Hörprobe in `samples`.

## Eckdaten

- Format: [Piper](https://github.com/OHF-Voice/piper1-gpl) (VITS, ONNX), 22 050 Hz, etwa 63 MB.
- Tempo: auf einem Ryzen 7 5700X3D rund 30-mal schneller als Echtzeit.
- Ähnlichkeit zur Vorlage (SpeechBrain ECAPA): 0,75 bis 0,87.

## Benutzen

```bash
pip install piper-tts
echo "Hallo, ich bin Nox. Was kann ich für dich tun?" | piper -m de_DE-erzaehler-medium.onnx -f hallo.wav
```

Die `.onnx`-Datei braucht ihre `.onnx.json` daneben.

## Wie die Stimme entstanden ist

Die Stimme ist vollständig synthetisch. Es wurde keine echte Person aufgenommen oder geklont.

1. **Texte:** 845 Sätze, geschrieben von einem lokalen Qwen-Modell zu Alltagsthemen eines Assistenten. Siehe `data/de/metadata.csv` und `scripts/make_corpus.py`.
2. **Lehrerstimme:** Mit [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) aus einer reinen Textbeschreibung entworfen und für alle Trainingsaufnahmen benutzt (`scripts/make_teacher_audio.py`).
3. **Kleine Stimme:** Mit Piper trainiert, Startpunkt war das freie Modell thorsten (CC0) (`scripts/train_voice.sh`).
4. **Prüfung:** Ähnlichkeit zur Vorlage mit `scripts/similarity.py`.

## Lizenz

- Modell, Trainingstexte, Hörprobe und Referenzaufnahme: Apache 2.0 (`LICENSE-MODELS`).
- Skripte: GPL 3.0 (`LICENSE`), weil sie Piper verwenden.

Verwendete Quellen: VoxCPM2 (Apache 2.0), Piper thorsten medium (CC0), piper1-gpl (GPL 3.0).

---

## English

A small, fast offline text-to-speech voice made for [Nox](https://github.com/VeridonNetzwerk/Nox): the **Erzaehler** (narrator), currently German only, about 63 MB, about 30 times faster than real time on a desktop CPU. Checked by a native German speaker. Fully synthetic: designed with VoxCPM2 from a text description, then distilled into a Piper model warm-started from the CC0 thorsten checkpoint. Model is Apache 2.0, scripts GPL 3.0.
