from openai import OpenAI

client = OpenAI()

while True:
    question = input("あなた: ")

    if question == "exit":
        print("終了します")
        break

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": question}
        ]
    )

    answer = response.choices[0].message.content

    print("AI:", answer)