from dotenv import load_dotenv
import os
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

def main():
  load_dotenv()
  model = os.getenv("LLM_MODEL")
  llm = ChatOllama(model=model)

  messages = []  # chat history
  system_message = SystemMessage(content = "you are a helpful assistance.")
  messages.append(system_message)

  while True:
    user_input = input("You: ")
    if user_input.lower() in [ 'exit', 'quit' ]: break
    human_message = HumanMessage(content=user_input)
    messages.append(human_message)
    ai_response = llm.invoke(messages)
    messages.append(AIMessage(content=ai_response.content))
    print(f"AI: {ai_response.content}")
 
if __name__ == "__main__":
    main()
