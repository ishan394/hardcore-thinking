import os
from serpapi import GoogleSearch

class SearchAgent:
    def __init__(self, api_key):
        self.api_key = api_key

    def search(self, query):
        try:
            params = {
                "engine": "google",
                "q": query,
                "api_key": self.api_key,
            }
            search = GoogleSearch(params)
            results = search.get_dict()
            return [result["link"] for result in results.get("organic_results", [])]
        except Exception as e:
            print(f"An error occurred in SearchAgent: {e}")
            return []


import trafilatura

class WebScrapingAgent:
    def scrape(self, url):
        try:
            # Download and extract the main text content using trafilatura
            content = trafilatura.extract(trafilatura.fetch_url(url))
            return content
        except Exception as e:
            print(f"An error occurred in WebScrapingAgent while fetching {url}: {e}")
            return None


from openai import OpenAI

class SummarizationAgent:
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def summarize(self, text):
        if not text:
            return None
        try:
            # Truncate text to avoid exceeding token limits for the prompt
            max_prompt_length = 4000
            if len(text) > max_prompt_length:
                text = text[:max_prompt_length]

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that summarizes text."},
                    {"role": "user", "content": f"Summarize the following text:\n\n{text}"}
                ],
                max_tokens=150,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"An error occurred in SummarizationAgent: {e}")
            return None
