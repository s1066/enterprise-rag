# 题库加载器:读取 questions.jsonl,提供按题型筛选、统计等基础能力
# 用法:python3 load_data.py  → 打印结构报告
import json
import collections
from pathlib import Path

DATA = Path(__file__).parent / "data" / "questions.jsonl"


def load_questions(path=DATA):
    """读入 jsonl,返回 list[dict]。jsonl=每行一个独立JSON,适合逐行流式处理大文件"""
    return [json.loads(line) for line in open(path, encoding="utf-8")]


def stats(qs):
    """结构报告:题型分布、文档数分布——写 README 和规划子集时用"""
    print(f"题目总数: {len(qs)}")
    print("\n=== 题型分布 ===")
    for t, n in collections.Counter(q["question_type"] for q in qs).most_common():
        print(f"  {t:25s} {n}")
    print("\n=== 标准文档数分布 ===")
    c = collections.Counter(len(q.get("expected_doc_ids", [])) for q in qs)
    for k in sorted(c):
        print(f"  {k} 个文档: {c[k]} 题")


def by_type(qs, *types):
    """按题型筛选。例: by_type(qs, 'basic', 'semantic')"""
    return [q for q in qs if q["question_type"] in types]


def in_subset(qs, available_ids):
    """判断哪些题的标准文档全部落在语料子集内——只有这些题在子集上评测才公平"""
    return [q for q in qs if set(q["expected_doc_ids"]) <= available_ids]


if __name__ == "__main__":
    stats(load_questions())
