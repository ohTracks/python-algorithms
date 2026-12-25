from openai import OpenAI

client = OpenAI()
user_prompt = input("Enter a quesion: ")
system_prompt = "Limit answers to a single sentence."

response = client.responses.create(
    input = user_prompt,
    model="gpt-6-luna"
)

print(response.output_text)




