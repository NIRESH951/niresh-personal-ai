from niresh_model import ABSTAIN, load_model, predict

def main():
    model = load_model("models/niresh_personal_ai.joblib")
    print("\nNIRESH PERSONAL AI")
    print("Ask questions about Niresh. Type 'exit' to quit.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        result = predict(question, model)
        print(f"\nNiresh: {result['answer']}")
        if result["matched"]:
            print(
                f"[Matched category: {result['category']} | "
                f"similarity: {result['score']:.3f}]"
            )
        else:
            print(f"[No reliable match | best similarity: {result['score']:.3f}]")
        print()

if __name__ == "__main__":
    main()
