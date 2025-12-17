import ollama

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

   
    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="gemma2:2b",
        messages=messages
    )


    assistant_message = response["message"]["content"]
    print("Gemma:", assistant_message)

    
    messages.append({"role": "assistant", "content": assistant_message})
