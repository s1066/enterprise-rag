# Enterprise RAG 知识库问答

基于 RAG 的企业知识库问答系统:检索、引用、评测、兜底,对标初级 FDE 岗位要求。

## 当前状态
- [x] D1: API 跑通(DeepSeek,OpenAI 兼容格式)
- [ ] D2: 数据集(EnterpriseRAG-Bench)加载与结构分析
- [ ] W2: 完整 RAG 链路(切分/向量检索/重排/引用)
- [ ] W3: 500 题评测集跑分与迭代
- [ ] W4: Streamlit 上线 + 架构文档

## 运行
```bash
python3 run.py
```

## 结构
```
run.py      # 脚本(每周迭代)
data/       # 数据集(见 .gitignore,不入库)
```
