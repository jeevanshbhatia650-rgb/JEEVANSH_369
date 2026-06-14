import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    return re.findall(r'[a-z0-9]+', text.lower())


class MiniBM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        self.docs = [tokenize(d) for d in docs]
        self.k1 = k1
        self.b = b
        self.avgdl = sum(len(d) for d in self.docs) / max(1, len(self.docs))
        self.df: Counter[str] = Counter()
        for d in self.docs:
            for t in set(d):
                self.df[t] += 1

    def score(self, query: str) -> list[float]:
        q = tokenize(query)
        n = len(self.docs)
        out = []
        for doc in self.docs:
            tf = Counter(doc)
            dl = len(doc)
            s = 0.0
            for term in q:
                df = self.df.get(term, 0)
                if df == 0:
                    continue
                idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
                f = tf[term]
                s += idf * (f * (self.k1 + 1)) / (f + self.k1 * (1 - self.b + self.b * dl / max(1e-9, self.avgdl)))
            out.append(s)
        return out
