# d3_demo.py:单文档问答 —— 从题库取一道真题,加载标准文档,让模型作答,对比标准答案
# 这是"微型评测":验证 模型+完整文档 能答对题。W2 的问题就是:44466 份文档时怎么"找到"该喂哪份?
# 运行:python3 d3_demo.py
import json
import os
from pathlib import Path

from openai import OpenAI

ROOT = Path(__file__).parent
DATA = ROOT / "data"


def load_key():
    """密钥加载顺序:环境变量 > .env 文件(12-factor 配置原则,密钥永不进代码)"""
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key:
        env_file = ROOT / ".env"
        if env_file.exists():
            for line in env_file.read_text().splitlines():
                if line.startswith("DEEPSEEK_API_KEY="):
                    key = line.split("=", 1)[1].strip()
    assert key and not key.startswith("在这里"), "没找到 key:设环境变量或写 .env"
    return key


def find_doc(doc_id):
    """按文档ID(dsid_xxx)在语料中定位文件。W2 会换成向量库检索,这里是它的朴素版"""
    for path in DATA.rglob(f"{doc_id}*"):
        return path
    raise FileNotFoundError(doc_id)


def main():
    # 1) 取第一道 basic 题(basic=单文档+关键词明确,是系统的底线题)
    q = next(json.loads(l) for l in open(DATA / "questions.jsonl") if json.loads(l)["question_type"] == "basic")
    doc_id = q["expected_doc_ids"][0]
    print(f"题目 {q['question_id']} [{q['question_type']}]")
    print(f"问题: {q['question']}")
    print(f"标准文档: {doc_id}\n")

    # 2) 读入标准文档全文(这份约11KB,远小于模型上下文,可以整篇喂)
    doc_path = find_doc(doc_id)
    doc_text = doc_path.read_text(encoding="utf-8")
    print(f"文档 {doc_path.name}({len(doc_text)} 字符)已加载\n")

    # 3) 调模型:temperature=0 保证可复现,system 强调只根据文档回答
    client = OpenAI(api_key=load_key(), base_url="https://api.deepseek.com")
    resp = client.chat.completions.create(
        model="deepseek-flash",
        temperature=0,
        messages=[
            {"role": "system", "content": "你是一个严谨的文档问答助手。只根据提供的文档回答,文档中没有的信息明确说'文档中未提及'。"},
            {"role": "user", "content": f"文档:\n{doc_text}\n\n问题:{q['question']}\n\n请回答(不超过三句话):"},
        ],
    )

    # 4) 对比:模型答案 vs 标准答案(人工快速判断,W3 换成自动化评分)
    print("=== 模型回答 ===")
    print(resp.choices[0].message.content)
    print("\n=== 标准答案 ===")
    print(q["gold_answer"])
    print(f"\n--- 本次消耗 {resp.usage.total_tokens} tokens(输入 {resp.usage.prompt_tokens} + 输出 {resp.usage.completion_tokens})")


if __name__ == "__main__":
    main()
