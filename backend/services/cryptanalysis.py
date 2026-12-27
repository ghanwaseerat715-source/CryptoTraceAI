import string, math
ALPHA = string.ascii_uppercase
def caesar(text, shift):
    out=[]
    for c in text:
        if c.isalpha():
            base=ord('A') if c.isupper() else ord('a')
            out.append(chr((ord(c)-base+shift)%26+base))
        else: out.append(c)
    return ''.join(out)
def atbash(text):
    return ''.join((chr((ord('Z')-(ord(c)-ord('A')))) if c.isupper() else chr(ord('z')-(ord(c)-ord('a'))) if c.islower() else c) for c in text)
def vigenere(text, key, decrypt=False):
    if not key or not key.isalpha(): raise ValueError("Key must contain alphabetic characters")
    key=key.upper(); j=0; out=[]
    for c in text:
        if c.isalpha():
            base=ord('A') if c.isupper() else ord('a')
            shift=ord(key[j%len(key)])-65
            out.append(chr((ord(c)-base+(-shift if decrypt else shift))%26+base)); j+=1
        else: out.append(c)
    return ''.join(out)
def frequency(text):
    letters=[c.upper() for c in text if c.isalpha()]
    total=len(letters)
    return {c: round(letters.count(c)/total,4) for c in sorted(set(letters))} if total else {}
def index_of_coincidence(text):
    letters=[c.upper() for c in text if c.isalpha()]
    n=len(letters)
    return round(sum(letters.count(c)*(letters.count(c)-1) for c in set(letters))/(n*(n-1)),5) if n>1 else 0.0
def entropy(text):
    if not text: return 0.0
    return round(-sum((text.count(c)/len(text))*math.log2(text.count(c)/len(text)) for c in set(text)),4)
def analyze(text):
    candidates=[]
    for shift in range(26):
        plain=caesar(text, -shift)
        # English-frequency heuristic, not an ML certainty claim
        common=sum(plain.lower().count(x) for x in "etaoin")
        candidates.append({"cipher":"Caesar","shift":shift,"plaintext_candidate":plain,"heuristic_score":common})
    candidates.sort(key=lambda x:x["heuristic_score"], reverse=True)
    return {"length":len(text),"frequency":frequency(text),"index_of_coincidence":index_of_coincidence(text),
            "entropy_bits_per_character":entropy(text),"candidates":candidates[:5],
            "notice":"Heuristic candidates only; short text and non-English plaintext reduce reliability."}
