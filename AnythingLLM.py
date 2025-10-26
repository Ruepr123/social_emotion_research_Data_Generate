import json
import random
import requests

API_BASE_URL = "http://localhost:3001/api/v1" #Replace SERVER_IP with your server IP
AUTH_TOKEN = "W4EA3M7-XCCMDRK-KYC1VSP-FM7XQX2"  # Replace API_TOKEN with API token
MAX_EPOCH = 8
TOPIC = [
    "人生意义（成长）",
    "自我成长（成长）",
    "自我接纳（成长）",
    "压力管理（成长）",
    "性格完善（成长）",
    "人格特质（成长）",
    "心理咨询（治疗）",
    "倾诉倾听（治疗）",
    "创伤治疗（治疗）",
    "行为失常（治疗）",
    "心理测评（治疗）",
    "治疗方法（治疗）",
    "懒惰（行为）",
    "困惑（行为）",
    "控制（行为）",
    "焦虑（行为）",
    "讨好（行为）",
    "熬夜（行为）",
    "逃避（行为）",
    "手机依赖（行为）",
    "同理心（人际）",
    "社交恐惧（人际）",
    "朋友（人际）",
    "舍友同学（人际）",
    "沟通（人际）",
    "人际边界（人际）",
    "抑郁情绪（情绪）",
    "情绪调节（情绪）",
    "情绪表达（情绪）",
    "家庭创伤（家庭）",
    "家人控制（家庭）",
    "家庭关系（家庭）"
]


def new_thread(workspace):
    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json"
    }
    response = requests.post(f"{API_BASE_URL}/workspace/{workspace}/thread/new", headers=headers)
    return response.json().get('thread').get('slug')

def delete_thread(workspace, thread):
    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json"
    }
    requests.delete(f"{API_BASE_URL}/workspace/{workspace}/thread/{thread}", headers=headers)

def send_chat_message(message, workspace, thread, mode="chat"):
    headers = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "message": message,
        "mode": mode
    }
    response = requests.post(f"{API_BASE_URL}/workspace/{workspace}/thread/{thread}/chat", json=data, headers=headers)
    return response.json().get('textResponse')
    # if response.status_code == 200:
    #     print("Message sent successfully.")
    #     print("Response:", response.json().get('textResponse'))
    # else:
    #     print("Failed to send message.")
    #     print("Response:", response.json())

def add_message_to_history(history: list, role, content):
    history.append({"role": role, "content": content})

if __name__ == "__main__":
    # 为user和assistant各新建一个聊天线程，同一线程下的聊天记录会保留
    user_thread_slug = new_thread('user')
    assistant_thread_slug = new_thread('assistant')

    history = []
    topic = random.choice(TOPIC)
    print(topic)

    user_prompt = f'你将扮演一名青少年，我将扮演一名心理医生，接下来我俩会进行几轮谈话。\n谈话的内容主题和{topic}相关\n谈话的轮数至少5轮，至多8轮，你想要结束时请作结束语。当我回复你的结束语之后，输出\"本次对话结束\"，用于我停止对话。\n直接输出对话内容，不要输出其他任何东西\n那么现在开始对话：\n你最近有什么烦恼或者有遇到什么问题吗？'
    assistant_prompt = '你将扮演一名心理医师，我将扮演一名青少年，接下来我俩会进行几轮对话。\n谈话的轮数至少5轮，至多8轮。\n直接输出对话内容，不要输出其他任何东西。\n对话过程中注意各类咨询技巧和沟通方法。\n不要在对话内容中输出分点。\n如果你明白了，请回答我，然后接下来将由我开始对话。'

    user_message = ''
    assistant_message = ''
    epoch = 0

    send_chat_message(assistant_prompt,'assistant',assistant_thread_slug)
    while epoch <= MAX_EPOCH:
        user_message = send_chat_message(user_prompt,'user',user_thread_slug)
        if user_message.find('本次对话结束') != -1:
            break
        add_message_to_history(history,'user',user_message)

        assistant_message = send_chat_message(user_message,'assistant',assistant_thread_slug)
        add_message_to_history(history,'assistant',assistant_message)

        user_prompt = assistant_message
        epoch += 1

    print(history)

    delete_thread('user',user_thread_slug)
    delete_thread('assistant',assistant_thread_slug)

    with open('AnythingLLM.jsonl','a',encoding='utf-8') as f:
        f.write(json.dumps({
            "topic":topic,
            "messages":history
        },indent=4,ensure_ascii=False))

    

