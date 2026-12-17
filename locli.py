import ollama
MODEL = "qwen3.5:0.8b"
messages = []

print("╭" + "-" * 80 + "╮")
print(f"| {'LoCLI' + " " * 55 + 'type /quit to exit'} |")
print(f"| {'Model: ' + MODEL:<78} |")
print("╰" + "-" * 80 + "╯")
print()

while True:
    print()
    prompt = input("> ")
    print()

    if prompt == "/quite":
        break

    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(model=MODEL, messages=messages, think=False)

    reply = response.message.content
    print(reply)

    messages.append({"role": "assistant", "content": reply})