# usage: pronounce.py [de]  - self-check. say(text, lang) respells listed words so the voice reads them right (works with any Piper).
import re, sys
from functools import lru_cache
from pathlib import Path

@lru_cache
def rules(lang):
    f = Path(__file__).parent.parent / "pronounce" / f"{lang}.tsv"
    if not f.exists(): return None, {}
    words = dict(l.split("\t") for l in f.read_text("utf-8").splitlines() if l)
    alt = "|".join(sorted(map(re.escape, words), key=len, reverse=True))
    return re.compile(rf"\b({alt})(s?)\b"), words

def say(text, lang="de"):
    pat, words = rules(lang)
    if not pat: return text
    return pat.sub(lambda m: words[m[1]] + m[2], text)

if __name__ == "__main__":
    assert say("Der Commit ist da.") == "Der Kommitt ist da."
    assert say("Zwei Bugs.") == "Zwei Baggs."
    assert say("Er stand backend am Ofen.") == "Er stand backend am Ofen."  # German word, lowercase
    assert say("Der backende Teig") == "Der backende Teig"
    assert say("Der Bugatti") == "Der Bugatti"
    assert say("Commit", "fr") == "Commit"
    print("ok")
