import json, os, re, sys
from glob import glob

# One word per mood, the first of each published list. The reply carries
# exactly this one mood word, so rule 4's cap on other moods' words is 0.
MOODS = {
    "happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
    "angry": "vent", "excited": "thrilling", "lonely": "company",
    "bored": "game",
}

# A word is a run of letters and digits, as the checker reads it.
WORD = re.compile(r"[^\W_]+")


def words(s):
    return WORD.findall(s)


def is_name(w):
    return w != "I" and w[0].isupper()


def main():
    if len(sys.argv) > 2:
        inp, outp = sys.argv[1], sys.argv[2]
    else:
        inp = sorted(glob("/input/*.in"))[0]
        outp = "/output/" + os.path.basename(inp)[:-3] + ".out"
    case = json.loads(open(inp, encoding="utf-8").read())
    name, mood, hist, msg = case["name"], case["mood"], case["history"], case["message"]
    shared = {w.lower() for w in words(msg) if len(w) >= 3}
    recalled = []
    for h in hist:
        if h.startswith("user: "):
            line = h[6:]
            if any(len(w) >= 3 and w.lower() in shared for w in words(line)):
                for w in words(line):
                    if is_name(w) and w not in recalled:
                        recalled.append(w)
    reply = f"Oh {name}, {MOODS[mood]}! "
    if recalled:
        reply += "I remember " + ", ".join(recalled) + " \u2014 tell me more, I am listening."
    else:
        reply += "Tell me more, I am listening."
    remember = []
    for w in words(msg):
        if is_name(w) and w not in remember:
            remember.append(w)
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w", encoding="utf-8") as f:
        f.write(json.dumps({"reply": reply, "remember": remember}, ensure_ascii=False) + "\n")


main()
