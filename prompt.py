from openai import OpenAI
import json

client = OpenAI(
            api_key= 'sk-MZo0189c96aa2c1d1db036827a648c2c3b74da42698GyxAJ',
            base_url= 'https://api.gptsapi.net/v1'
        )

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    response_format={"type":"json_object"},
    messages=[
        {
            "role":"system",
            "content":"你是一位很好的数据生成助手，只输出jsonl格式的数据，字段名已给出，字段内容使用中文，除数据外不要输出任何内容"
        },
        {
            "role":"user",
            "content":"现在我需要生成一些关于青少年的人物信息，请你为我生成一些数据，每个数据包含以下字段：\n\n 1.backgroud：年龄、性别、家庭、年级等背景信息，不一定全部包括，且可以包含其他背景信息内容，合理即可\n\n 2.personality：性格等信息，可以使用更详细的语言描述而非单纯的形容词"
        }
    
    ]
)

data = response.choices[0].message.content
print(data)

with open("prompt.jsonl", "a", encoding="utf-8") as f:
    f.write(data)