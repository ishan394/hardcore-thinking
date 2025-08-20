"""
Query Analysis Module (QAM)

This module is responsible for understanding user queries.
It uses NLP techniques to identify intent, entities, and context.
"""

import nltk

class QueryAnalysisModule:
    """
    A class to analyze user queries.
    """

    def __init__(self):
        """
        Initializes the QueryAnalysisModule.
        Downloads necessary NLTK data.
        """
        self._ensure_nltk_resources()

    def _ensure_nltk_resources(self):
        """
        Ensures that the necessary NLTK resources are available.
        """
        # It appears that in some environments, punkt_tab needs to be downloaded separately.
        resources = {
            "tokenizers/punkt": "punkt",
            "taggers/averaged_perceptron_tagger": "averaged_perceptron_tagger",
            "tokenizers/punkt_tab": "punkt_tab",
            "taggers/averaged_perceptron_tagger_eng": "averaged_perceptron_tagger_eng",
        }
        for path, name in resources.items():
            try:
                nltk.data.find(path)
            except LookupError:
                nltk.download(name)

    def analyze(self, query: str) -> dict:
        """
        Analyzes a user query to extract tokens and part-of-speech tags.

        Args:
            query: The user query string.

        Returns:
            A dictionary containing the tokens and POS tags.
        """
        tokens = nltk.word_tokenize(query)
        pos_tags = nltk.pos_tag(tokens)

        return {
            "tokens": tokens,
            "pos_tags": pos_tags
        }

if __name__ == '__main__':
    qam = QueryAnalysisModule()
    sample_query = "What is the capital of France and its population?"
    analysis = qam.analyze(sample_query)
    print(f"Query: {sample_query}")
    print(f"Analysis: {analysis}")
