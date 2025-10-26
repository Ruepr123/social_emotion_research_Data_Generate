import json
from openai import OpenAI
import random

topics = ["自尊", "焦虑", "抑郁", "人际关系", "学业压力", "家庭问题", "自我认知", "情绪管理", "身份认同"]
model = "gpt-4o" #"gpt-3.5-turbo-0125"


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
            model=model,
            messages=messages,
            temperature=1.0
        )
        return completion.choices[0].message.content

# 以json格式将消息添加到历史消息
def add_message_to_history(history: list, role, content):
    history.append({"role": role, "content": content})

def get_random_line(file_path):
    with open(file_path, 'r',encoding="utf-8") as file:
        lines = file.readlines()  # 读取所有行
    random_line = random.choice(lines)  # 随机选择一行
    return json.loads(random_line)  # 将选择的行转换为 JSON 对象

# 进行一次多轮对话
def chat_for_one_turn(id):
    topic = random.choice(topics)
    user = GPTClient()
    assistant = GPTClient()

    user_history = []
    assistant_history = []
    messages_data = []

    # 对话轮数设置
    num_rounds = random.randint(5, 8)

    info = get_random_line("prompt.jsonl")

    # User和Assistant的prompt设定
    # user_prompt = f"你是一个6-18岁的青少年。这是一些关于你的信息：\n\n 1.背景：你正遭遇一些{topic}方面的问题。这让你感觉困扰。\n\n 2.个性：你可以自己决定自己的性格与说话风格。\n\n 而我将扮演一名专业的心理医师与你对话，关于我们的对话，有一些要求：\n\n 1.尽可能符合现实生活中心理咨询的谈话内容，单次对话长度不要太长，不要列点，要更像说话。\n\n 2.加上历史消息，对话的轮数应该不小于5轮。\n\n 3.谈话内容由你开始。\n\n 4.当你想要结束谈话时，请在语句中至少包含包含关键词\"谢谢\"，其他任何时候不要触发关键词\"谢谢\""
    user_prompt = f"你是一个6-18岁的青少年。\n\n 你的相关信息为{info}。\n\n 而我将扮演一名专业的心理医师与你对话，关于我们的对话，有一些要求：\n\n 1.尽可能符合现实生活中心理咨询的谈话内容，单次对话长度不要太长，不要列点，要更像说话。\n\n 2.加上历史消息，对话的轮数应该不小于5轮。\n\n 3.谈话内容由你开始，且你每次回复完需要等待我的消息。\n\n 4.当你想要结束谈话时，请在语句中至少包含包含关键词\"谢谢\"，其他任何时候不要触发关键词\"谢谢\""
    assistant_prompt = f"你是一位专业的心理医师，擅长处理青少年的各类心理、情绪方面的问题。\n\n 我将扮演一位青少年向你进行心理咨询。请表现出共情并引导探索解决方案。\n\n 关于我们的对话，有一些要求：\n\n 1.尽可能符合现实生活中心理咨询的谈话内容。\n\n 2.单次对话长度限制在三句话之内，模拟谈话的风格。\n\n 3.当我提到关键词\"谢谢\"时，意味着谈话结束，这时候请作结束语而不是继续提问。\n\n 4.不要做任何罗列清单等类似的破坏谈话风格的操作"

    # 提出问题引导User回答作为一次多轮对话数据的开始
    user_history.append({"role": "system", "content": user_prompt})
    # user_history.append({"role": "user", "content": "可以给我讲讲你遇到了什么问题吗?"})
    assistant_history.append({"role": "system", "content": assistant_prompt})

    # 每进行一轮对话，更新历史消息并打印本轮结果
    for i in range(num_rounds):
        user_response = user.get_response(user_history)
        add_message_to_history(user_history, "assistant", user_response)
        add_message_to_history(assistant_history, "user", user_response)
        add_message_to_history(messages_data, "user", user_response)
        print(f"user: {user_response}")

        assistant_response = assistant.get_response(assistant_history)
        add_message_to_history(user_history, "user", assistant_response)
        add_message_to_history(assistant_history, "assistant", assistant_response)
        add_message_to_history(messages_data, "assistant", assistant_response)
        print(f"assistant: {assistant_response}")

        if user_response.find("谢谢") != -1:
            break
    
    print("-----------------------------------------------")

    # 储存数据
    with open("GPTdata_case.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "id":id,
            "topic":topic,
            "model":model,
            "messages":messages_data
        },indent=4,ensure_ascii=False))


if __name__ == '__main__':
    for i in range(50):
        chat_for_one_turn(i)
