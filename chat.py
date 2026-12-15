import os
from dotenv  import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key = os.environ.get("DEEPSEEK_API_KEY"),
    base_url = "https://api.deepseek.com",
)

messages = [
    {"role" : "system","content":"你是一个乐于助人的助手。"},
]

while True:
    user_input = input("你：")
    if user_input == "exit":
        break

    messages.append({"role":"user","content":user_input})

    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
    )
    reply=response.choices[0].message.content

    print("AI:",reply)

    messages.append({"role":"assistant","content":reply})




