# my_flow.py:用 PocketFlow 写的最小流水线(2 个节点)
# 目的:亲手体会 prep / exec / post 生命周期和 shared 白板机制
# 运行:python3 my_flow.py
from pocketflow import Node, Flow


class MakeQuestions(Node):
    """节点 A:出题人 —— 往白板写 3 个问题"""

    def prep(self, shared):
        # prep:从白板拿原料。这里取"主题"
        return shared.get("topic", "RAG")

    def exec(self, prep_res):
        # exec:干活。注意这里不碰 shared——原料已由 prep 递进来
        t = prep_res
        return [f"{t} 解决什么问题?", f"{t} 的核心流程是什么?", f"怎么评测 {t} 的效果?"]

    def post(self, shared, prep_res, exec_res):
        # post:把结果写回白板,返回动作名给调度员
        shared["questions"] = exec_res
        return "default"  # 走默认边


class AnswerQuestions(Node):
    """节点 B:答题人 —— 从白板读问题,逐条回答"""

    def prep(self, shared):
        return shared.get("questions", [])

    def exec(self, items):
        # W1 结束后,这里会替换成真正的 DeepSeek 调用
        return [f"Q: {q}\nA: (占位答案,W2 接入模型)" for q in items]

    def post(self, shared, prep_res, exec_res):
        for line in exec_res:
            print(line)
        shared["answered"] = len(exec_res)
        return "done"


# 组装流水线:出题 >> 答题,从出题节点启动
make_q = MakeQuestions()
answer_q = AnswerQuestions()
make_q >> answer_q  # >> 就是源码第 17 行的 __rshift__,等价于 next()

flow = Flow(start=make_q)

# run 传入初始白板——整个流水线的所有数据都从这里流转
shared = {"topic": "RAG"}
flow.run(shared)

print(f"\n共回答 {shared['answered']} 个问题,白板最终状态: {list(shared.keys())}")
