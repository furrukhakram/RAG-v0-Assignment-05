import argparse

from rag_assignment_05.answer import answer_question


def main():
    parser = argparse.ArgumentParser(
        description="Ask questions about your Local SEO documents."
    )

    parser.add_argument(
        "question",
        help="Your question about Local SEO"
    )

    args = parser.parse_args()

    result = answer_question(args.question)

    print("\nANSWER:")
    print(result.answer)

    print("\nCITATIONS:")

    if result.citations:
        for citation in result.citations:
            print(f"Source: {citation.source}")
            print(f"Chunk ID: {citation.chunk_id}")
            print()
    else:
        print("No citations available.")


if __name__ == "__main__":
    main()
