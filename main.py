from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def main():
    print("🧠 BrainRot LangChain + Ollama Demo\n")
    
    # Initialize Ollama LLM (using deepseek-r1 based on your running models)
    llm = OllamaLLM(
        model="mistral-nemo:latest",
        base_url="http://localhost:11434"
    )
    
    # Create a simple prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant."),
        ("user", "{input}")
    ])
    
    # Create a simple chain
    chain = prompt | llm | StrOutputParser()
    
    # Example 1: Simple question
    print("Example 1: Simple Question")
    print("-" * 50)
    response = chain.invoke({"input": "Make a very intersting horror story that keeps the people on the edge of their seats. Vet captivating and thrilling. Keep it for 2 minutes narration time."})
    print(f"Response: {response}\n")
    
    # Example 2: Interactive mode
    print("\nExample 2: Interactive Chat (type 'quit' to exit)")
    print("-" * 50)
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye! 👋")
            break
        
        response = chain.invoke({"input": user_input})
        print(f"AI: {response}\n")


if __name__ == "__main__":
    main()
