from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

def main():
    # Initialize model
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )

    print("🤖 Chatbot is ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Chatbot: Goodbye! 👋")
            break

        # Treat each message independently (no memory)
        messages = [HumanMessage(content=user_input)]

        response = llm.invoke(messages)
        print(f"Chatbot: {response.content}\n")


if __name__ == "__main__":
    main()
