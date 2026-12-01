from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ResumeRAG:
    def __init__(self, chunk_size=650, overlap=100):
        self.chunk_size, self.overlap = chunk_size, overlap
        self.chunks, self.vectorizer, self.matrix = [], None, None

    def build_index(self, text):
        words = text.split()
        step = max(1, self.chunk_size - self.overlap)
        self.chunks = [" ".join(words[i:i+self.chunk_size]) for i in range(0, len(words), step)]
        if not self.chunks: self.chunks = [text]
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.chunks)

    def retrieve(self, query, top_k=3):
        if self.matrix is None: return []
        qv = self.vectorizer.transform([query])
        scores = cosine_similarity(qv, self.matrix).flatten()
        ids = scores.argsort()[::-1][:top_k]
        return [self.chunks[i] for i in ids if scores[i] > 0]
