import unittest
from unittest.mock import patch, MagicMock
from src.agents import SearchAgent, WebScrapingAgent, SummarizationAgent

class TestAgents(unittest.TestCase):
    @patch("src.agents.GoogleSearch")
    def test_search_agent_success(self, mock_google_search):
        mock_search = MagicMock()
        mock_search.get_dict.return_value = {"organic_results": [{"link": "https://example.com"}]}
        mock_google_search.return_value = mock_search
        agent = SearchAgent("test_api_key")
        results = agent.search("test query")
        self.assertEqual(results, ["https://example.com"])

    @patch("src.agents.GoogleSearch", side_effect=Exception("API Error"))
    def test_search_agent_failure(self, mock_google_search):
        agent = SearchAgent("test_api_key")
        results = agent.search("test query")
        self.assertEqual(results, [])

    @patch("trafilatura.fetch_url")
    @patch("trafilatura.extract")
    def test_web_scraping_agent_success(self, mock_extract, mock_fetch_url):
        mock_fetch_url.return_value = "<html><body><p>Test content</p></body></html>"
        mock_extract.return_value = "Test content"
        agent = WebScrapingAgent()
        content = agent.scrape("https://example.com")
        self.assertEqual(content, "Test content")

    @patch("trafilatura.fetch_url", side_effect=Exception("Network Error"))
    def test_web_scraping_agent_failure(self, mock_fetch_url):
        agent = WebScrapingAgent()
        content = agent.scrape("https://example.com")
        self.assertIsNone(content)

    @patch("src.agents.OpenAI")
    def test_summarization_agent_success(self, mock_openai_client):
        mock_completion = MagicMock()
        mock_completion.choices = [MagicMock()]
        mock_completion.choices[0].message = MagicMock()
        mock_completion.choices[0].message.content = "Test summary"
        mock_instance = MagicMock()
        mock_instance.chat.completions.create.return_value = mock_completion
        mock_openai_client.return_value = mock_instance
        agent = SummarizationAgent("test_api_key")
        summary = agent.summarize("Test content")
        self.assertEqual(summary, "Test summary")

    @patch("src.agents.OpenAI")
    def test_summarization_agent_failure(self, mock_openai_client):
        mock_instance = MagicMock()
        mock_instance.chat.completions.create.side_effect = Exception("API Error")
        mock_openai_client.return_value = mock_instance
        agent = SummarizationAgent("test_api_key")
        summary = agent.summarize("Test content")
        self.assertIsNone(summary)

    def test_summarization_agent_no_content(self):
        agent = SummarizationAgent("test_api_key")
        summary = agent.summarize(None)
        self.assertIsNone(summary)
        summary = agent.summarize("")
        self.assertIsNone(summary)

if __name__ == "__main__":
    unittest.main()
