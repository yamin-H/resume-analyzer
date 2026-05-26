from langchain_core.messages import HumanMessage, AIMessage

chat_history = []

def add_human_message(message):
    chat_history.append(HumanMessage(content=message))

def add_ai_message(message):
    chat_history.append(AIMessage(content=message))

def get_history():
    return chat_history

def clear_history():
    chat_history.clear()