"""Generate a sentence corpus with any OpenAI-compatible chat endpoint.

usage: make_corpus.py LANG COUNT OUT.txt
env:   LLM_URL (default http://127.0.0.1:11434/v1), LLM_KEY, LLM_MODEL
The Nox TTS corpora were written by a local Qwen model.
"""
import json, os, re, sys, random, urllib.request
URL = os.environ.get("LLM_URL", "http://127.0.0.1:11434/v1").rstrip("/")
KEY = os.environ.get("LLM_KEY", "none")
MODEL = os.environ.get("LLM_MODEL", "qwen")
lang, target, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
T = {"de": ["Mathe einfach erklären", "Programmieren und Fehlersuche", "lockerer Smalltalk", "Termine, Uhrzeiten und Wetter", "Naturwissenschaft", "Geschichte", "Kochen und Rezepte", "PC, Technik und Software", "Rückfragen an den Nutzer", "Motivation und Lob", "Fehler eingestehen und Lösungen anbieten", "Musik, Filme und Serien", "Reisen und Orte", "Schule und Hausaufgaben", "Gesundheit und Sport", "Videospiele", "Nachrichten im neutralen Ton", "Schritt-für-Schritt-Anleitungen", "deutsche Sätze mit englischen Fachwörtern wie Update, Commit, Browser, Feature", "kurze Antworten und Ausrufe", "Zahlen, Preise und Daten ausgeschrieben", "Zusammenfassungen von Texten"],
     "en": ["explaining math simply", "programming and debugging", "casual small talk", "appointments, times and weather", "science", "history", "cooking and recipes", "computers and software", "asking the user follow-up questions", "motivation and praise", "admitting mistakes and offering fixes", "music, films and series", "travel and places", "school and homework", "health and sports", "video games", "neutral news style", "step-by-step instructions", "short answers and exclamations", "numbers, prices and dates written out as words", "summaries of documents", "everyday questions"]}["de" if lang=="de" else "en"]
L = {"de":"Deutsch","en":"English","es":"Spanish","fr":"French","it":"Italian","ja":"Japanese","ko":"Korean","nl":"Dutch","pl":"Polish","pt":"Brazilian Portuguese","ru":"Russian","tr":"Turkish","zh":"Simplified Chinese"}[lang]
CJK = lang in ("ja","zh")
have = [l.strip() for l in open(out, encoding="utf-8")] if os.path.exists(out) else []
seen = set(have)
while len(have) < target:
    th = random.choice(T)
    p = (f"Write 40 different natural sentences in {L} that an AI assistant named Nox might say out loud. Topic: {th}. "
         "Vary length between 5 and 28 words, mix statements, questions and exclamations. Write all numbers as words. Use natural everyday language for a native speaker. "
         "No lists, no numbering, no quotes, no markdown, no emojis. One sentence per line, nothing else.")
    b = {"model": MODEL, "messages": [{"role": "user", "content": p}], "temperature": 0.9, "reasoning_effort": "none", "max_tokens": 3000}
    r = urllib.request.Request(URL + "/chat/completions", data=json.dumps(b).encode(), headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"})
    try: txt = json.load(urllib.request.urlopen(r, timeout=900))["choices"][0]["message"]["content"]
    except Exception as e: print("err", e, flush=True); continue
    new = []
    for l in txt.splitlines():
        l = re.sub(r"^\s*([-*•]|\d+[.)])\s*", "", l).strip().strip('"„“')
        n = len(l) if CJK else len(l.split())
        ok = (6 <= n <= 60) if CJK else (4 <= n <= 32)
        if ok and not re.search(r"[0-9０-９#*_`<>\[\]{}|~]", l) and l[-1:] in ".!?。！？" and l not in seen:
            seen.add(l); new.append(l)
    have += new
    with open(out, "a", encoding="utf-8") as f: f.writelines(x + "\n" for x in new)
    print(lang, len(have), th, flush=True)
