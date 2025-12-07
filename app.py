import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# 1. Page Configuration
st.set_page_config(
    page_title="Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Chat Assistant")

# 2. Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model selection
    model_name = st.text_input(
        "Model Name", 
        value="llama3", 
        help="Enter the name of the Ollama model you want to use (e.g., llama3, mistral, phi3)."
    )
    
    # System message editing
    system_message_input = st.text_area(
        "System Message", 
        value="You are a helpful assistant.",
        height=150,
        help="Define the AI's persona and behavior."
    )
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", type="primary"):
        st.session_state.chat_history = [SystemMessage(content=system_message_input)]
        st.rerun()

# 3. State Management
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SystemMessage(content=system_message_input)]

# 4. Cached LLM Initialization
@st.cache_resource
def get_llm(model: str):
    """
    Initialize the LLM. Cached to prevent reloading on every interaction.
    """
    return ChatOllama(model=model)

try:
    llm = get_llm(model_name)
except Exception as e:
    st.error(f"Failed to load model '{model_name}'. Make sure Ollama is running.")
    st.stop()

# 5. Display Chat History
# We skip the first message if it's a SystemMessage to keep the UI clean
for message in st.session_state.chat_history:
    if isinstance(message, SystemMessage):
        continue
        
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

# 6. Chat Input & Streaming Response
if user_input := st.chat_input("Type your message here..."):
    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Add user message to history
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    
    # Generate and stream AI response
    with st.chat_message("assistant"):
        # Helper to stream content from LangChain chunks
        def stream_generator():
            stream = llm.stream(st.session_state.chat_history)
            for chunk in stream:
                yield chunk.content

        # st.write_stream handles the generator and updates the UI in real-time
        response_content = st.write_stream(stream_generator())
        
    # Add AI response to history
    st.session_state.chat_history.append(AIMessage(content=response_content))
