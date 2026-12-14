# D1:第一次调用大模型 API —— 跑通它,然后换问题玩
# 用法:先把你的 key 填到下面 KEY 那行(或用 export 存到环境变量),然后 python3 run.py
import os
from openai import OpenAI

# DeepSeek 的接口兼容 OpenAI 格式:只换 base_url 和 key,代码通用所有兼容厂商
KEY = os.environ.get("DEEPSEEK_API_KEY", "在这里填你的key")

client = OpenAI(
    api_key=KEY,
    base_url="https://api.deepseek.com",
)

resp = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        # system:给模型设定身份和规则,整段对话的"宪法"
        {"role": "system", "content": "你是一个简洁的技术导师,回答不超过三句话。"},
        # user:你这次说的话
        {"role": "user", "content": "用一句话解释什么是API"},
    ],
    temperature=0.3,  # 0=最确定,1=最随机。分类/抽取用低值,创意用高值
)

# 回复结构:resp.choices[0].message.content 就是模型的回答
print(resp.choices[0].message.content)

# 顺带看两件事:用了多少 token(=花了多少钱)、finish_reason(为什么停)
print("---")
print("消耗 token:", resp.usage.total_tokens)
print("停止原因:", resp.choices[0].finish_reason)
