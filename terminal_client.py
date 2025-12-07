import requests

def chat():
    print("Start chatting with the bot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Exiting chat...")
            break
        try:
            response = requests.get(
                "http://127.0.0.1:8000/chatapp/get_response/",
                params={"message": user_input}
            )
            print("Bot:", response.json().get("response"))
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    chat()

