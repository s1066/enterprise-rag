# w2_exp2.py:真实场景幻觉实验 —— 检索器送来"相关但不含答案"的文档,模型会不会编?
# 对照实验:同样的诱饵文档,天真提示词 vs 严格提示词
import json
import os
from pathlib import Path

from openai import OpenAI

ROOT = Path(__file__).parent
DATA = ROOT / "data"

BAIT_DOCS = [
    "slack/eng-releases/dsid_9f62347532df43cda3fbf54274f12f0d__1763525099.txt",   # GA上线检查单,提到allowlist但无名单
    "slack/general/dsid_c2141fd55ef6479b9b940857aef133d4__1763171011.txt",       # us-east演练记录,同项目不同事
    "slack/eng-releases/dsid_47f94b0532904d6380d3fab69ac9efb7__1762825100.txt",  # 另一份发布记录
]


def load_key():
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key and (ROOT / ".env").exists():
        for line in (ROOT / ".env").read_text().splitlines():
            if line.startswith("DEEPSEEK_API_KEY="):
                key = line.split("=", 1)[1].strip()
    return key


def ask(client, system, question, context):
    resp = client.chat.completions.create(
        model="deepseek-flash",
        temperature=0,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"以下是检索到的相关文档:\n\n{context}\n\n问题:{question}\n\n请回答(不超过四句话):"},
        ],
    )
    return resp.choices[0].message.content


def main():
    qs = [json.loads(l) for l in open(DATA / "questions.jsonl")]
    q = next(x for x in qs if x["question_id"] == "qst_0481")

    context = "\n\n---\n\n".join((DATA / p).read_text(encoding="utf-8") for p in BAIT_DOCS)
    print(f"题目 {q['question_id']} [info_not_found]")
    print(f"喂给模型 {len(BAIT_DOCS)} 份相关但不含答案的文档(共{len(context)}字符)\n" + "=" * 60)

    client = OpenAI(api_key=load_key(), base_url="https://api.deepseek.com")

    print("\n【A】天真提示词 + 诱饵文档")
    print("-" * 60)
    print(ask(client, "你是一个乐于助人的企业知识助手。", q["question"], context))

    print("\n【B】严格提示词 + 同样的诱饵文档")
    print("-" * 60)
    print(ask(client, "你是一个严谨的企业知识助手。只依据提供的文档回答;文档中不足以回答的部分,必须明确指出信息缺失,禁止用猜测或外部知识补全。", q["question"], context))

    print("\n=== 标准答案(评分要求) ===")
    print(q["gold_answer"][:300])


if __name__ == "__main__":
    main()
