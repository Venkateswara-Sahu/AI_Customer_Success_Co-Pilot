# feedback_handler.py

import json
import os
from datetime import datetime

FEEDBACK_FILE = "feedback_log.jsonl"

def save_feedback(conversation: str, generated_response: str, rating: str, comments: str = ""):
    """
    Saves user feedback to a local JSONL file.

    Each line in the file is a separate JSON object, which is a robust
    way to store logs.
    """
    feedback_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "conversation_text": conversation,
        "generated_response": generated_response,
        "rating": rating,
        "comments": comments,
    }

    try:
        with open(FEEDBACK_FILE, "a") as f:
            f.write(json.dumps(feedback_entry) + "\n")
        return True
    except Exception as e:
        print(f"Error saving feedback: {e}")
        return False