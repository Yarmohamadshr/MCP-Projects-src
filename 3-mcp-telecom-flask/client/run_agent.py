from dotenv import load_dotenv
load_dotenv()  # This must be FIRST before anything else

from client.claude_mcp_client import ClaudeMCPClient


def main():
    client = ClaudeMCPClient()

    print("Telecom AI Agent CLI")
    print("Type a question, or type 'exit' to quit.\n")

    while True:
        query = input("> ").strip()

        if query.lower() in ["exit", "quit"]:
            break

        if not query:
            continue

        result = client.run_query_sync(query)

        print("\n--- Result ---")
        print(result)
        print("--------------\n")


if __name__ == "__main__":
    main()