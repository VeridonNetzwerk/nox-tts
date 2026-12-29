# Nox TTS

Eine kleine, schnelle Vorlesestimme für [Nox](https://github.com/VeridonNetzwerk/Nox), den lokalen KI-Assistenten. Sie läuft komplett offline auf dem Prozessor und braucht keine Grafikkarte.

Die Stimme heißt **Erzähler**: ein junger, ruhiger, freundlicher Sprecher.

| Sprache | Datei | Getestet |
|---|---|---|
| Deutsch (Deutschland) | `de_DE-erzaehler-medium.onnx` | von einem deutschen Muttersprachler gegengehört |
| Englisch (USA) | `en_US-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Englisch (Großbritannien) | `en_GB-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Spanisch | `es_ES-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Französisch | `fr_FR-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Italienisch | `it_IT-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Portugiesisch (Brasilien) | `pt_BR-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Japanisch | `ja_JP-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Chinesisch (Mandarin) | `zh_CN-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Koreanisch | `ko_KR-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Niederländisch | `nl_NL-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Polnisch | `pl_PL-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Russisch | `ru_RU-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |
| Türkisch | `tr_TR-erzaehler-medium.onnx` | nicht von einem Muttersprachler geprüft |

Weitere Sprachen sind geplant. Die Modelle liegen unter [Releases](https://github.com/VeridonNetzwerk/nox-tts/releases), Hörproben in `samples`.

## Eckdaten

- Format: [Piper](https://github.com/OHF-Voice/piper1-gpl) (VITS, ONNX), 22 050 Hz, etwa 63 MB.
- Tempo: auf einem Ryzen 7 5700X3D rund 30-mal schneller als Echtzeit.
- Ähnlichkeit zur Vorlage (SpeechBrain ECAPA, höher ist ähnlicher): Deutsch 0,75 bis 0,87, Englisch etwa 0,64 bis 0,74, Spanisch 0,79, Französisch 0,67, Italienisch 0,81, Portugiesisch 0,79, Japanisch 0,75, Chinesisch 0,66, Koreanisch 0,74, Niederländisch 0,79, Polnisch 0,75, Russisch 0,76, Türkisch 0,78.
- Japanisch und Chinesisch brauchen [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) mit den Extras `ja` bzw. `zh` (`pip install "piper-tts[ja,zh]"`); ältere Piper-Programme können sie nicht sprechen.

## Benutzen

```bash
pip install piper-tts
echo "Hallo, ich bin Nox. Was kann ich für dich tun?" | piper -m de_DE-erzaehler-medium.onnx -f hallo.wav
```

Die `.onnx`-Datei braucht ihre `.onnx.json` daneben.

## Englische Wörter im Deutschen

`pronounce/de.tsv` schreibt englische Wörter so um, wie man sie auf Deutsch spricht (z. B. „Cache“ → „Käsch“), damit die deutsche Stimme sie richtig liest. Nur der Text für die Stimme wird geändert. Groß-/Kleinschreibung zählt, damit etwa „backend“ (von backen) deutsch bleibt.

```python
from pronounce import say   # scripts/pronounce.py
text = say("Der Commit ist im Branch.")
```

## Wie die Stimme entstanden ist

Die Stimme ist vollständig synthetisch. Es wurde keine echte Person aufgenommen oder geklont.

1. **Texte:** 845 Sätze, geschrieben von einem lokalen Qwen-Modell zu Alltagsthemen eines Assistenten. Siehe `data/de/metadata.csv` und `scripts/make_corpus.py`.
2. **Lehrerstimme:** Mit [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) aus einer reinen Textbeschreibung entworfen und für alle Trainingsaufnahmen benutzt (`scripts/make_teacher_audio.py`).
3. **Kleine Stimme:** Mit Piper trainiert, Startpunkt war das freie Modell thorsten (CC0) (`scripts/train_voice.sh`).
4. **Prüfung:** Ähnlichkeit zur Vorlage mit `scripts/similarity.py`.

### Englisch

Die englischen Sätze (`data/en_us`, `data/en_gb`) wurden mit [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) gesprochen (Stimmen `am_michael` und `bm_george`, `scripts/make_source_audio_kokoro.py`), mit [Seed-VC](https://github.com/Plachtaa/seed-vc) in die Erzählerstimme umgewandelt (`scripts/convert_voice.py`), die Pausen gekürzt (`scripts/trim_pauses.py`) und dann mit Piper trainiert (250 Epochen).

### Weitere Sprachen

Spanisch, Französisch, Italienisch, Portugiesisch, Japanisch und Chinesisch wurden wie Englisch erzeugt (Kokoro, dann Seed-VC, je 850 Sätze). Bei Französisch ist die Kokoro-Vorlage eine Frauenstimme. Koreanisch, Niederländisch, Polnisch, Russisch und Türkisch wurden mit VoxCPM2 gesprochen (`scripts/make_source_audio_voxcpm.py`, je 500 Sätze) und dann umgewandelt. Trainiert mit 250 Epochen.

## Lizenz

- Modelle, Trainingstexte, Hörproben und Referenzaufnahme: Apache 2.0 (`LICENSE-MODELS`).
- Skripte: GPL 3.0 (`LICENSE`), weil sie Piper verwenden.

Verwendete Quellen: VoxCPM2 (Apache 2.0), Kokoro-82M (Apache 2.0), Seed-VC (GPL 3.0), Piper thorsten medium (CC0), piper1-gpl (GPL 3.0).

---

## English

A small, fast offline text-to-speech voice made for [Nox](https://github.com/VeridonNetzwerk/Nox): the **Erzaehler** (narrator), about 63 MB per language, about 30 times faster than real time on a desktop CPU. Available in German, English (US and GB), Spanish, French, Italian, Brazilian Portuguese, Japanese, Mandarin Chinese, Korean, Dutch, Polish, Russian and Turkish. Only the German voice was checked by a native speaker. Japanese and Chinese need piper1-gpl with the `ja` / `zh` extras.

Fully synthetic. German: designed with VoxCPM2 from a text description. Other languages: Kokoro-82M recordings (Korean, Dutch, Polish, Russian, Turkish: VoxCPM2) converted to the narrator voice with Seed-VC. Each voice is a Piper model warm-started from the CC0 thorsten checkpoint. Models are Apache 2.0, scripts GPL 3.0.
