"""
Query Analysis Module (QAM)

This module is responsible for understanding user queries.
It uses NLP techniques to identify intent, entities, and context.
"""

import spacy

class QueryAnalysisModule:
    """
    A class to analyze user queries using spacy.
    """

    def __init__(self):
        """
        Initializes the QueryAnalysisModule.
        Loads the spacy model, downloading it if necessary.
        """
        self.nlp = self._load_spacy_model()

    def _load_spacy_model(self):
        """
        Loads the spacy model, downloading it if necessary.
        """
        try:
            return spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading spacy model 'en_core_web_sm'...")
            from spacy.cli import download
            download("en_core_web_sm")
            return spacy.load("en_core_web_sm")

    def analyze(self, query: str) -> dict:
        """
        Analyzes a user query to extract tokens, part-of-speech tags,
        and named entities.

        Args:
            query: The user query string.

        Returns:
            A dictionary containing the tokens, POS tags, and named entities.
        """
        doc = self.nlp(query)

        tokens = [token.text for token in doc]
        pos_tags = [(token.text, token.pos_) for token in doc]
        entities = [(ent.text, ent.label_) for ent in doc.ents]

        return {
            "tokens": tokens,
            "pos_tags": pos_tags,
            "entities": entities
        }

if __name__ == '__main__':
    qam = QueryAnalysisModule()
    sample_query = "What is the capital of France and its population?"
    analysis = qam.analyze(sample_query)
    print(f"Query: {sample_query}")
    print(f"Analysis: {analysis}")
