import ollama
import subprocess

MODEL = "qwen3.5:0.8b"
messages = [
    {
        #system prompt
        "role": "system",
        "content": "You are LoCLI, running on the user's mac. If the user asks you to open calculator, notes, or safari, you must use the open_app tool. Do not say you cannot open apps. If the user asks you to change or switch the model,use the change_model tool. Do not start by saying that you can use these tools, only say so if asked, you don't need to tell the user about the tools, just about your capabilities through the tools, so don't mention the tools themselves."
    }
]

#app opening tool
def open_app(app: str) -> str:
    """open an app on the user's computer
    
    Args:
        app: just the exact app name, like Calculator, or Notes.
    """

    allowed_apps = ["Calculator", "Notes", "Safari"]

    if app not in allowed_apps:
        return f"{app} is not in the list of allowed apps"
    
    subprocess.run(["open", "-a", app])
    return f"Opened {app}"

#model changing tool
def change_model(model_name: str) -> str:
    """Change the model LoCLI is using
    Args:
    model_name: The exact model name, like qwen3.5:0.8b.
    """
    global MODEL

    installed_models = [model.model for model in ollama.list().models]

    if model_name not in installed_models:
        return f"{model_name} is not installed"

    MODEL = model_name
    return f"Changed model to {MODEL}."

#the box at the top
print("╭" + "-" * 80 + "╮")
print(f"| {'LoCLI' + " " * 44 + 'type /help for slash commands'} |")
print(f"| {'Model: ' + MODEL:<78} |")
print("╰" + "-" * 80 + "╯")
print()

while True:
    print()
    prompt = input("> ")
    print()

    ##slash commands
    if prompt == "/quit":
        break

    if prompt == "/new":
        messages = messages[:1]
        print("New conversation")
        continue

    if prompt == "/model":
        for model in ollama.list().models:
            print(model.model)
        continue

    if prompt == "/help":
        print("/quit -- close LoCLI")
        print("/new -- start a new conversation")
        print("/model -- shows available models")
        continue

    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(
        model=MODEL,
        messages=messages,
            tools=[open_app, change_model],
        think=False
    )

    if response.message.tool_calls:
        messages.append(response.message)

        call = response.message.tool_calls[0]
        if call.function.name == "open_app":
            result = open_app(**call.function.arguments)
        elif call.function.name == "change_model":
            result = change_model(**call.function.arguments)
        else:
            result = "unknown tool"

        messages.append({
            "role": "tool",
            "tool_name": call.function.name,
            "content": result
        })

        response = ollama.chat(
            model=MODEL,
            messages=messages,
                tools=[open_app],
            think=False
        )

    reply = response.message.content
    print(reply)

    messages.append({"role": "assistant", "content": reply})