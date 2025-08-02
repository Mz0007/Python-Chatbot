from openai import OpenAI

client = OpenAI(
api_key="",
base_url=""
)
while True:
    user_input= input("you: ")
    if user_input.lower == "quit":
        print("bot: Goodbye!")
        break
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role":"system","content":"You are a cricket bot.Reply only to prompts about cricket"},
            {"role":"user","content":user_input}
        ]
    )

print("Bot: ",response.choices[0].message.content)