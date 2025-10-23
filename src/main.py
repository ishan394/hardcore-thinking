import os
from datetime import datetime
from agents import SearchAgent, WebScrapingAgent, SummarizationAgent

def main():
    # Get API keys from environment variables
    # Please set the SERPAPI_API_KEY and OPENAI_API_KEY environment variables
    serpapi_api_key = os.environ.get("SERPAPI_API_KEY")
    openai_api_key = os.environ.get("OPENAI_API_KEY")

    if not serpapi_api_key or not openai_api_key:
        print("Please set the SERPAPI_API_KEY and OPENAI_API_KEY environment variables.")
        return

    # Instantiate agents
    search_agent = SearchAgent(serpapi_api_key)
    scraping_agent = WebScrapingAgent()
    summarization_agent = SummarizationAgent(openai_api_key)

    # Get user input
    while True:
        query = input("Enter a research topic: ")
        if query.strip():
            break
        print("Please enter a valid research topic.")

    # Sanitize the query to create a valid filename
    safe_query = "".join(c for c in query if c.isalnum() or c in (' ', '_')).rstrip()
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"research_results_{safe_query.replace(' ', '_')}_{timestamp}.md"

    with open(filename, "w") as f:
        f.write(f"# Research Results for: {query}\n\n")

        # Orchestrate the agents
        urls = search_agent.search(query)
        for url in urls:
            print(f"Scraping {url}...")
            content = scraping_agent.scrape(url)
            if content:
                print("Summarizing content...")
                summary = summarization_agent.summarize(content)
                if summary:
                    print(f"URL: {url}\nSummary: {summary}\n")
                    f.write(f"## URL: {url}\n\n")
                    f.write(f"**Summary:**\n\n{summary}\n\n")
                    f.write("---\n\n")

    print(f"Research results saved to {filename}")

if __name__ == "__main__":
    main()
