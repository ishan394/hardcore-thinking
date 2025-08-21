from src.qam.qam import QueryAnalysisModule
from src.krm.krm import KnowledgeRetrievalModule

def main():
    """
    Main function to run the Deep Research AI Agent CLI.
    """
    print("Deep Research AI Agent CLI")
    print("Enter your query below, or type 'exit' to quit.")

    qam = QueryAnalysisModule()
    krm = KnowledgeRetrievalModule()

    while True:
        query = input("> ")
        if query.lower() in ["exit", "quit"]:
            break

        # 1. Analyze the query
        analysis = qam.analyze(query)
        print("\n--- Query Analysis ---")
        print(analysis)

        # 2. Retrieve information
        retrieved_info = krm.retrieve(analysis)
        print("\n--- Retrieved Information ---")
        for info in retrieved_info:
            print(info)
        print("-" * 20)


if __name__ == "__main__":
    main()
