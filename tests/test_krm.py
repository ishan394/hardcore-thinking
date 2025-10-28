import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.krm.krm import KnowledgeRetrievalModule

class TestKnowledgeRetrievalModule(unittest.TestCase):
    """
    Test suite for the Knowledge Retrieval Module.
    """

    def setUp(self):
        """
        Set up the test case.
        """
        self.krm = KnowledgeRetrievalModule()

    def test_retrieve_found(self):
        """
        Test the retrieve method when information is found.
        """
        qam_output = {'entities': [('France', 'GPE')]}
        expected_info = ["Information about France: {'capital': 'Paris', 'population': '65.27 million'}"]

        retrieved_info = self.krm.retrieve(qam_output)
        self.assertEqual(retrieved_info, expected_info)

    def test_retrieve_not_found(self):
        """
        Test the retrieve method when no information is found.
        """
        qam_output = {'entities': [('Germany', 'GPE')]}
        expected_info = ["I'm sorry, I don't have any information on that topic."]

        retrieved_info = self.krm.retrieve(qam_output)
        self.assertEqual(retrieved_info, expected_info)

if __name__ == '__main__':
    unittest.main()
