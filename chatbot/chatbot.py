import re
import datetime

# -----------------------------
# Knowledge Base (Domain Q&A)
# -----------------------------
knowledge_base = {
    "what is ai": "AI (Artificial Intelligence) is the ability of machines to mimic human intelligence.",
    "what is machine learning": "Machine Learning is a part of AI where computers learn patterns from data.",
    "what is deep learning": "Deep Learning is a type of Machine Learning that uses neural networks with many layers.",
    "what is chatbot": "A chatbot is a program that can simulate a conversation with a human.",
    "what is python": "Python is a popular programming language used for web, AI, automation, and more.",
}

# -----------------------------
# Intents and Rule-Based Replies
# -----------------------------
intents = [
    {
        "intent": "greeting",
        "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"\bgood morning\b", r"\bgood evening\b"],
        "responses": [
            "Hello! 😊 How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Nice to see you 😄"
        ]
    },
    {
        "intent": "help",
        "patterns": [r"\bhelp\b", r"\bwhat can you do\b", r"\bhow do you work\b"],
        "responses": [
            "I can greet you, do small talk, and answer basic AI-related questions.",
            "You can ask me things like: What is AI? What is machine learning? Or just say hello 😊"
        ]
    },
    {
        "intent": "small_talk",
        "patterns": [r"\bhow are you\b", r"\bhow is it going\b", r"\bwhat's up\b"],
        "responses": [
            "I'm doing great 😄 Thanks for asking! How about you?",
            "I'm good! Ready to chat. What about you?",
            "Doing fine 😊 What’s going on with you?"
        ]
    },
    {
        "intent": "goodbye",
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bexit\b", r"\bquit\b"],
        "responses": [
            "Goodbye! 👋 Have a great day!",
            "Bye! It was nice talking to you 😊",
            "See you later! 👋"
        ]
    }
]

# -----------------------------
# Conversation Log File
# -----------------------------
LOG_FILE = "conversation_log.txt"


def log_conversation(user_msg, bot_msg):
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{time}] USER: {user_msg}\n")
        f.write(f"[{time}] BOT : {bot_msg}\n\n")


def match_intent(user_input):
    for intent in intents:
        for pattern in intent["patterns"]:
            if re.search(pattern, user_input):
                return intent
    return None


def check_knowledge_base(user_input):
    # normalize input
    user_input = user_input.lower().strip()

    # exact match
    if user_input in knowledge_base:
        return knowledge_base[user_input]

    # partial match (if user types extra words)
    for question in knowledge_base:
        if question in user_input:
            return knowledge_base[question]

    return None


def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # 1) Check knowledge base
    kb_answer = check_knowledge_base(user_input)
    if kb_answer:
        return kb_answer

    # 2) Check intents (pattern matching)
    intent = match_intent(user_input)
    if intent:
        return intent["responses"][0]  # always first response for simplicity

    # 3) Default fallback response
    return "Sorry, I don't understand that. Try asking: What is AI? Or type 'help' 😊"


def main():
    print("=== Simple Rule-Based Chatbot ===")
    print("Type 'bye' or 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        bot_reply = chatbot_response(user_input)
        print("Bot:", bot_reply)

        # Log conversation
        log_conversation(user_input, bot_reply)

        # Exit if goodbye intent
        if re.search(r"\b(bye|goodbye|exit|quit)\b", user_input.lower()):
            break


if __name__ == "__main__":
    main()
