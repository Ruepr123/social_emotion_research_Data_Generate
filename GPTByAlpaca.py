import json
from openai import OpenAI
import random

FILE_PATH = "SoulChatCorpus-sft-multi-Turn.json"
EXAMPLE_NUM = 5
DATA_NUM = 5
MODEL = 'gpt-4o'

# 随机使用数据集中的数据作为示例数据
def get_example_date(file_path,num_entries):
    with open(file_path,'r',encoding="utf-8") as data_file:
        data = json.load(data_file)
    
    example_data = random.sample(data,min(num_entries,len(data)))
    return example_data

class GPTClient():
    def __init__(self):
        self.APIKEY = 'sk-MZo0189c96aa2c1d1db036827a648c2c3b74da42698GyxAJ'
        self.baseURL = 'https://api.gptsapi.net/v1'
        self.client = self.init_connection()

    # 初始化Client
    def init_connection(self):
        return OpenAI(
            api_key=self.APIKEY,
            base_url=self.baseURL
        )

    # 调用Client得到回复内容
    def get_response(self, messages: list):
        completion = self.client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=1.0
        )
        return completion.choices[0].message.content

if __name__ == '__main__':
    prompt = '请输出不同主题的青少年相关的心理咨询相关的对话数据，输出数据需要符合要求。\n'
    prompt += '要求：\n'
    prompt += '0.对话数据内容和青少年相关，不要出现同事、婚姻、性等与青少年相关度较低的内容。\n'
    prompt += '1.输出的每条数据为json格式。\n'
    prompt += '2.两条数据之间使用换行符分割。\n'
    prompt += '3.完整的数据输出为jsonl格式，即字典的罗列，如{json数据}{json数据}{json数据}。\n'
    prompt += '4.每条数据的具体字段内容：{\"topic\":\"二级标题（一级标题）\",\"messages\":\"对话内容\"}。\n'
    prompt += '5.每条数据内部和每套数据之间的缩进要符合规范，便于数据的查看。\n'
    prompt += '6.topic字段的标题自拟，例如：\"懒惰（行为）\"、\"家庭关系（家庭）\"等。\n'
    prompt += '7.对话内容为中文，messages字段的主要格式与内容参照示例数据。\n'
    prompt += '8.对话内容要多样化，不能输出重复、相似的数据内容。\n'
    prompt += '9.每条数据的中messages字段的对话内容至少包含5轮对话，至多包含8轮对话（对话双方各说一句话为一轮）。\n'
    prompt += '10.且确保对话内容完整，结束对话时尽可能使用结束语。\n'
    prompt += f'11.总共输出{DATA_NUM}条数据。\n'
    prompt += '12.直接输出数据，不要输出其他任何内容。\n'
    prompt += '示例数据（仅参考messages字段）：\n'
    prompt += f'{get_example_date(FILE_PATH,EXAMPLE_NUM)}'
    
    client = GPTClient()
    generate_data = client.get_response([{
        'role':'user',
        'content':prompt
    }])

    print(generate_data)
    with open('GPTByAlpaca.jsonl','a',encoding='utf-8') as data:
        data.write(generate_data)
        data.write('\n')
    