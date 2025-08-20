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
        expected_tokens = ['What', 'is', 'the', 'capital', 'of', 'France', '?']
        expected_pos_tags = [('What', 'WP'), ('is', 'VBZ'), ('the', 'DT'), ('capital', 'NN'), ('of', 'IN'), ('France', 'NNP'), ('?', '.')]

        analysis = self.qam.analyze(query)

        self.assertEqual(analysis['tokens'], expected_tokens)
        self.assertEqual(analysis['pos_tags'], expected_pos_tags)

if __name__ == '__main__':
    unittest.main()
