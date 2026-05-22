 

from typing import Dict, List
from datetime import datetime

# session_id -> chat history
chat_history: Dict[str, List[dict]] = {}


# ----------------------------
# Add memory
# ----------------------------
def add_to_memory(session_id: str, question: str, answer: str):
    """
    Store Q/A per session with timestamp
    """

    if session_id not in chat_history:
        chat_history[session_id] = []

    chat_history[session_id].append({
        "question": question,
        "answer": answer,
        "timestamp": datetime.now().isoformat()
    })

    # keep only last 5 interactions per session
    if len(chat_history[session_id]) > 5:
        chat_history[session_id].pop(0)


# ----------------------------
# Format memory for LLM
# ----------------------------
def format_memory(session_id: str, limit: int = 5) -> str:
    """
    Convert chat history into LLM-readable context
    """

    history = chat_history.get(session_id, [])

    if not history:
        return ""

    return "\n".join(
        [
            f"Q: {item['question']}\nA: {item['answer']}"
            for item in history[-limit:]
        ]
    )


# ----------------------------
# Get raw history (API/debugging)
# ----------------------------
def get_history(session_id: str):
    """
    Returns raw chat history
    """
    return chat_history.get(session_id, [])


# ----------------------------
# Clear memory (NEW - IMPORTANT)
# ----------------------------
def clear_memory(session_id: str):
    """
    Reset memory for a session
    Useful for new chat / interview demo
    """
    if session_id in chat_history:
        del chat_history[session_id]


# ----------------------------
# Get all sessions (DEBUG / BONUS)
# ----------------------------
def get_all_sessions():
    """
    Useful for debugging / scaling explanation
    """
    return list(chat_history.keys())