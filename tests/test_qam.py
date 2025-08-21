import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.qam.qam import QueryAnalysisModule

class TestQueryAnalysisModule(unittest.TestCase):
    """
    Test suite for the Query Analysis Module.
    """

    def setUp(self):
        """
        Set up the test case.
        """
        self.qam = QueryAnalysisModule()

    def test_analyze(self):
        """
        Test the analyze method.
        """
        query = "What is the capital of France?"

        analysis = self.qam.analyze(query)

        # Check tokens
        self.assertEqual(analysis['tokens'], ['What', 'is', 'the', 'capital', 'of', 'France', '?'])

        # Check POS tags for a key word
        self.assertIn(('France', 'PROPN'), analysis['pos_tags'])

        # Check entities
        self.assertIn(('France', 'GPE'), analysis['entities'])
        self.assertEqual(len(analysis['entities']), 1)

if __name__ == '__main__':
    unittest.main()
