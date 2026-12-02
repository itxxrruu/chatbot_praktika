import utils
client, MODEL_NAME = utils.getModel()

messages = [
    {
        "role": "system",
        "content": (
            "Zu euskarazko laguntzaile bat zara. "
            "Erantzun zuzenean, euskaraz eta esaldi osoetan, "
            "inolako aurrekaririk idatzi gabe. "
            "Ez erabili beste hizkuntzarik. "
            "Ez badakizu zerbait, esan 'Ez dakit' eta ez asmatu."
        )
    }
]

while True:
    question = input("\nZure galdera: ")
    print("Galdera bidaltzen...")

    messages.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.2,
        max_tokens=600,
        top_p=0.95,
        frequency_penalty=0.2,
        presence_penalty=0,
        stop=None,
        stream=True
    )

    print("\nErantzuna: ")    
    bot_response = ""
    for event in response:
        if event.choices and event.choices[0].delta.content:
            content = event.choices[0].delta.content
            print(content, end="", flush=True)
            bot_response += content

    print("\n")
    messages.append({"role": "assistant", "content": bot_response})

    