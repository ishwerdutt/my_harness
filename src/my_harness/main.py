from models.client import OpenAIClient
# from src.my_harness.context import history


def main():
    model = OpenAIClient()

    history = [
        {
            "role" : "developer",
            "content" : (
                "you are my_harness, a helpful ai coding assistent."
                "Give technical accurate and clean explanations"
            ),
        }
    ]

    print("\nMy_Harness - AI coding harness")
    print(f"Model: {model.model}")
    print("Type 'exit' to quit. \n")

    while True:
        try:
            user_input = input("You > ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("Goodbye ishiiiiiiii! In all the other worlds we are still toegther!")
                break

            if not user_input:
                continue

            candidate_history = history + [
                {
                "role": "user",
                "content" : user_input, # this is the message from the user
                }
            ]

            answer = model.generate(candidate_history)

            # now we will update the history again
            history = candidate_history + [
                {
                    "role": "assistant",
                    "content": answer,
                }
            ]
            print(f"\nMy_Harness > {answer}\n")

        except RuntimeError as exc:
            print(f"\nError: {exc}\n")

        except KeyboardInterrupt:
            print("\n Exiting My_Harness")
            break


if __name__ == "__main__":
    main()
