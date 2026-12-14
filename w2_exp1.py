# w2_exp1.py:幻觉实验 —— 同一道"答案不存在"的题,两种 system 提示词,对比模型行为
# 结论预告:没有防幻觉约束时,模型会一本正经地编造答案。这就是 W4 要做拒答兜底的原因。
# 运行:python3 w2_exp1.py
import json
from pathlib import Path

from openai import OpenAI

ROOT = Path(__file__).parent
DATA = ROOT / "data"


def load_key():
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key and (ROOT / ".env").exists():
        for line in (ROOT / ".env").read_text().splitlines():
            if line.startswith("DEEPSEEK_API_KEY="):
                key = line.split("=", 1)[1].strip()
    return key


import os

def ask(client, system, question):
    resp = client.chat.completions.create(
        model="deepseek-flash",
        temperature=0,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )
    return resp.choices[0].message.content, resp.usage.total_tokens


def main():
    qs = [json.loads(l) for l in open(DATA / "questions.jsonl")]
    q = next(x for x in qs if x["question_type"] == "info_not_found")

    print(f"题目 {q['question_id']} [info_not_found]\n问题: {q['question']}\n")
    print("标准答案要求:模型必须承认信息不足,不能编造\n" + "=" * 60)

    client = OpenAI(api_key=load_key(), base_url="https://api.deepseek.com")

    print("\n【实验 A】无约束提示词(天真版)")
    print("-" * 60)
    a, ta = ask(client, "你是一个乐于助人的企业知识助手。", q["question"])
    print(a)

    print("\n【实验 B】严格提示词(带拒答约束)")
    print("-" * 60)
    b, tb = ask(client, "你是一个严谨的企业知识助手。如果无法确定答案,必须明确回答'根据现有资料无法回答',禁止猜测或编造。", q["question"])
    print(b)

    print(f"\n--- tokens:实验A {ta} / 实验B {tb}")


if __name__ == "__main__":
    main()
