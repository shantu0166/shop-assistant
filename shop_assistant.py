import time
from google import genai
from google.genai import types

client = genai.Client(http_options=types.HttpOptions(timeout=30000))
MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-3.5-flash",
]

with open("faq.txt", encoding="utf-8") as f:
    faq = f.read()


def ask_ai(prompt):
    last_error = ""
    for model in MODELS:
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            print("  (answered by " + model + ")")
            return response.text
        except Exception as error:
            last_error = str(error)[:120]
            print("  [" + model + "] did not work: " + last_error)
            time.sleep(1)
    return "Sorry, none of the AI models answered. Last problem: " + last_error


print("Sunrise Bakery assistant. Type quit to stop.")

while True:
    question = input("\nAsk the shop assistant: ")
    if question.strip().lower() == "quit":
        break

    prompt = (
        "You are a helpful assistant for a small shop. "
        "Answer the customer's question using ONLY the information below. "
        "If the answer is not there, say: I don't know, please call the shop.\n\n"
        "INFORMATION:\n" + faq + "\n\n"
        "QUESTION: " + question
    )

    print(ask_ai(prompt))