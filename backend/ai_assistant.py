"""
ai_assistant.py
Rule-based AI troubleshooting assistant using TF-IDF + cosine similarity
to match user questions against a knowledge base. No external API needed.
"""

import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TroubleshootingAssistant:
    def __init__(self, kb_path: str):
        with open(kb_path) as f:
            self.knowledge_base = json.load(f)

        self.questions = [item["question"] for item in self.knowledge_base]
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def ask(self, user_query: str, threshold: float = 0.15) -> dict:
        """
        Finds the closest matching question in the knowledge base
        and returns its answer, along with a confidence score.
        """
        query_vector = self.vectorizer.transform([user_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score < threshold:
            return {
                "answer": "I don't have a confident answer for that yet. Try rephrasing, or check the troubleshooting_guide.md docs.",
                "confidence": round(best_score, 3),
                "matched_question": None
            }

        return {
            "answer": self.knowledge_base[best_idx]["answer"],
            "confidence": round(best_score, 3),
            "matched_question": self.knowledge_base[best_idx]["question"]
        }


if __name__ == "__main__":
    bot = TroubleshootingAssistant("../data/knowledge_base.json")
    test_queries = [
        "why was my record rejected",
        "discount rule not working",
        "how to add a new rule"
    ]
    for q in test_queries:
        result = bot.ask(q)
        print(f"Q: {q}")
        print(f"A: {result['answer']} (confidence: {result['confidence']})\n")