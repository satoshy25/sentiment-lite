# sentiment-lite — Ultra-lightweight sentiment analysis
import re, collections

POSITIVE_WORDS = {"good","great","love","amazing","excellent","wonderful","best","happy","awesome","fantastic","brilliant","perfect","nice","enjoy","recommend"}
NEGATIVE_WORDS = {"bad","terrible","hate","awful","worst","horrible","poor","ugly","boring","disappointing","broken","defective","waste","annoying","lousy"}
INTENSIFIERS = {"very","really","extremely","absolutely","totally","incredibly","super","highly"}
NEGATORS = {"not","no","never","dont","doesnt","isnt","wont","cant","barely","hardly"}

class SentimentLite:
    def __init__(self):
        self.history = collections.deque(maxlen=100)

    def analyze(self, text):
        tokens = re.findall(r"\w+", text.lower())
        score, negate, intensify = 0, False, 1.0
        for t in tokens:
            if t in NEGATORS: negate = True; continue
            if t in INTENSIFIERS: intensify = 1.5; continue
            if t in POSITIVE_WORDS:
                score += intensify * (1 if not negate else -1); negate = False; intensify = 1.0
            elif t in NEGATIVE_WORDS:
                score += intensify * (-1 if not negate else 1); negate = False; intensify = 1.0
        label = "positive" if score > 0 else "negative" if score < 0 else "neutral"
        return {"label": label, "score": round(score, 2), "confidence": round(min(abs(score)/len(tokens)*3, 1), 2)}

    def batch(self, texts): return [self.analyze(t) for t in texts]

if __name__ == "__main__":
    sa = SentimentLite()
    for t in ["I really love this!", "Absolutely terrible", "Not bad at all"]:
        print(t, "->", sa.analyze(t))
