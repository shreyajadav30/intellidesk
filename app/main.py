from app.services.llm_service import generate_response


def main():

    print("Welcome to IntelliDesk AI!")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        response = generate_response(user_input)

        print("\nAI:", response)
        print()


if __name__ == "__main__":
    main()