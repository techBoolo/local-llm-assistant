from dotenv import load_dotenv
import os
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_community.chat_message_histories import SQLChatMessageHistory

def main():
  load_dotenv()
  model = os.getenv("LLM_MODEL")
  llm = ChatOllama(model=model)

  chat_db = SQLChatMessageHistory(
    connection="sqlite:///chat_history.db",
    session_id="test_session_id"
  )

  system_message = SystemMessage(content = "you are a helpful assistance.")
  if len(chat_db.messages) == 0:
    chat_db.add_message(system_message)

  print("--- Chat History Loaded ---")
  for msg in chat_db.messages:
    print(f"{msg.type.upper()}: {msg.content}")
  print("---------------------------")

  while True:
    user_input = input("You: ")
    if user_input.lower() in [ 'exit', 'quit' ]: break
    # chat_db.add_message(HumanMessage(content=user_input))
    chat_db.add_user_message(user_input)

    ai_response = llm.invoke(chat_db.messages)
    # chat_db.add_message(AIMessage(content=ai_response.content))
    chat_db.add_ai_message(ai_response.content)

    print(f"AI: {ai_response.content}")
 
if __name__ == "__main__":
    main()
