
import faiss
import numpy as np

from database.db import (
    save_cache,
    get_all_valid_cache,
    get_all_learned_cache
)


class SemanticCache:

    def __init__(self, dimension=384):

        self.index = faiss.IndexFlatIP(dimension)

        self.questions = []
        self.answers = []
        self.sources = []

    def add(
        self,
        question,
        answer,
        embedding,
        source="LEARNED",
        save_to_db=True
    ):

        vector = np.array([embedding], dtype="float32")

        self.index.add(vector)

        self.questions.append(question)
        self.answers.append(answer)
        self.sources.append(source)

        if save_to_db:
            save_cache(question, answer, source)

    def load_from_database(self, model):

        faq_entries = get_all_valid_cache()
        learned_entries = get_all_learned_cache()

        for question, answer in faq_entries:

            embedding = model.encode(
                question,
                normalize_embeddings=True
            )

            self.add(
                question,
                answer,
                embedding,
                source="FAQ",
                save_to_db=False
            )

        for question, answer in learned_entries:

            embedding = model.encode(
                question,
                normalize_embeddings=True
            )

            self.add(
                question,
                answer,
                embedding,
                source="LEARNED",
                save_to_db=False
            )

        print("Official FAQs loaded:", len(faq_entries))
        print("Learned entries loaded:", len(learned_entries))

    def has_negation(self, question):

        negation_words = ["not", "no", "never", "nahi", "mat"]

        words = question.lower().split()

        for word in negation_words:

            if word in words:
                return True

        return False

    def search(self, embedding, question):

        if self.index.ntotal == 0:
            return None, 0.0

        if self.has_negation(question):
            return None, 0.0

        vector = np.array([embedding], dtype="float32")

        scores, indices = self.index.search(vector, 1)

        score = float(scores[0][0])
        idx = int(indices[0][0])

        threshold = 0.80

        if score >= threshold:

            matched_question = self.questions[idx]

            if self.has_negation(matched_question):
                return None, score

            return {
                "question": matched_question,
                "answer": self.answers[idx],
                "source": self.sources[idx]
            }, score

        return None, score
