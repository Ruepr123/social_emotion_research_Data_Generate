import random
from zhipuai import ZhipuAI
import json

topics = ["自尊", "焦虑", "抑郁", "人际关系", "学业压力", "家庭问题", "自我认知", "情绪管理", "身份认同"]
model = "glm-4"
files = ["Arts-of-Psycological-QA.pdf","Person-Centered.pdf","Person-Centered.pdf","Teenager-Case-Analysis.pdf","SoulChatCorpus-sft-multi-Turn.json"]
knowledge_id = "1814194642321883136"

class GLMClient():
    def __init__(self):
        self.APIKEY = "73c03e7bdff888506f177ffd0d01d5b3.4xabg6poG9TLKn28"
        self.client = ZhipuAI(api_key=self.APIKEY)
    
    def get_response(self,messages: list,knowledge_id):
        if knowledge_id == "404":
            response = self.client.chat.completions.create(
                model=model,
                messages=messages
            )
        else:
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                tools=[
                    {
                        "type": "retrieval",
                        "retrieval": {
                            "knowledge_id": knowledge_id,
                            "prompt_template": "从所有文档中找问题的答案或类似情况的解决办法。\n不要复述问题，直接开始回答。"
                        }
                    }
                ]
            )
        return response.choices[0].message.content
    
    # def create_knowledge(self):
    #     result = self.client.knowledge.create(
    #         embedding_id=3,
    #         name="心理咨询技巧与案例",
    #         description="包含各类心理学相关书籍和一个心理对话数据集"
    #     )
    #     return result.id
    
    # def upload_file(self,file_name,knowledge_id):
    #     self.client.knowledge.document.create(
    #         file=open(file_name, "rb"),
    #         purpose="retrieval",
    #         knowledge_id=knowledge_id
    #     )

    
def add_message_to_history(history: list, role, content):
    history.append({"role": role, "content": content})

def chat_for_one_turn(id):
    topic = random.choice(topics)
    user = GLMClient()
    assistant = GLMClient()

    # knowledge_id = assistant.create_knowledge()
    # print(knowledge_id)
    # for file in files:
    #     print("start uploading.......")
    #     assistant.upload_file(file,knowledge_id)
    #     print(f"successfully upload {file} ! ")

    user_history = []
    assistant_history = []
    messages_data = []

    # 对话轮数设置
    num_rounds = random.randint(5, 8)

    # User和Assistant的prompt设定
    user_prompt = f"你是一个6-18岁的青少年。这是一些关于你的信息：\n\n 1.背景：你正遭遇一些{topic}方面的问题。这让你感觉困扰。\n\n 2.个性：你可以自己决定自己的性格与说话风格。\n\n 关于我们的对话，有一些要求：\n\n 1.尽可能符合现实生活中心理咨询的谈话内容，单次对话长度不要太长，不要列点，要更像说话。\n\n 2.加上历史消息，对话的轮数应该不小于5轮。\n\n 3.谈话内容由你开始，且不要输出任何谈话内容以外的东西。\n\n 4.当你想要结束谈话时，请在语句中至少包含包含关键词\"谢谢\"，其他任何时候不要含有关键词\"谢谢\""
    assistant_prompt = f"你是一位专业的心理医师，擅长处理青少年的各类心理、情绪方面的问题。\n\n 我将扮演一位青少年向你进行心理咨询。请表现出共情并引导探索解决方案。\n\n 关于我们的对话，有一些要求：\n\n 1.尽可能符合现实生活中心理咨询的谈话内容。\n\n 2.单次对话长度不要太长，不要列点，不要列点，不要列点"

    user_history.append({"role": "user", "content": user_prompt})
    assistant_history.append({"role": "user", "content": assistant_prompt})
    # 每进行一轮对话，更新历史消息并打印本轮结果
    for i in range(num_rounds):
        user_response = user.get_response(user_history,404)
        add_message_to_history(user_history, "assistant", user_response)
        add_message_to_history(assistant_history, "user", user_response)
        add_message_to_history(messages_data, "user", user_response)
        print(f"user: {user_response}")

        assistant_response = assistant.get_response(assistant_history,knowledge_id)
        add_message_to_history(user_history, "user", assistant_response)
        add_message_to_history(assistant_history, "assistant", assistant_response)
        add_message_to_history(messages_data, "assistant", assistant_response)
        print(f"assistant: {assistant_response}")

        if user_response.find("谢谢") != -1:
            break

    # 储存数据
    with open("GLMdata_case.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "id":id,
            "topic":topic,
            "model":model,
            "messages":messages_data
        },indent=4,ensure_ascii=False))


if __name__ == '__main__':
    for i in range(30):
        chat_for_one_turn(i)