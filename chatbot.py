import tkinter as tk
from tkinter import scrolledtext


def get_response(message):
    message = message.lower().strip()

    # Internship first, so "internship" won't be mistaken for "hi"
    if "internship" in message:
        return "You can check the internship details and requirements on the official website."

    elif "course" in message or "courses" in message:
        return "We offer courses in Python, AI, Machine Learning and Web Development."

    elif "your name" in message or "who are you" in message:
        return "I am CodeAlpha FAQ Chatbot 🤖."

    elif message in ["hello", "hi", "hey"]:
        return "Hello! 👋 How can I help you?"

    elif "contact" in message:
        return "You can contact the support team through the official contact page."

    elif "timing" in message or "hours" in message:
        return "Our support hours are Monday to Friday, 9 AM to 6 PM."

    elif "fee" in message or "fees" in message:
        return "Please check the course details for the latest fee information."

    elif "thank" in message:
        return "You're welcome! 😊"

    elif "bye" in message:
        return "Goodbye! Have a great day! 👋"

    else:
        return "Sorry, I don't understand that question. Please try another FAQ."


def send_message():
    user_message = entry_box.get().strip()

    if user_message:
        chat_area.insert(tk.END, "You: " + user_message + "\n")
        response = get_response(user_message)
        chat_area.insert(tk.END, "Bot: " + response + "\n\n")
        entry_box.delete(0, tk.END)


def clear_chat():
    chat_area.delete("1.0", tk.END)


root = tk.Tk()
root.title("CodeAlpha - FAQ Chatbot")
root.geometry("700x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🤖 CodeAlpha FAQ Chatbot",
    font=("Arial", 22, "bold")
)
title.pack(pady=15)

chat_area = scrolledtext.ScrolledText(
    root,
    width=75,
    height=22,
    font=("Arial", 11)
)
chat_area.pack(padx=15, pady=10)

entry_box = tk.Entry(
    root,
    width=55,
    font=("Arial", 12)
)
entry_box.pack(side=tk.LEFT, padx=(25, 5), pady=10)

send_button = tk.Button(
    root,
    text="Send",
    command=send_message,
    font=("Arial", 11, "bold"),
    padx=15
)
send_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_chat,
    font=("Arial", 11),
    padx=15
)
clear_button.pack(side=tk.LEFT, padx=5)

root.bind("<Return>", lambda event: send_message())

root.mainloop()