# Enterprise RAG 知识库问答

基于 RAG 的企业知识库问答系统:检索、引用、评测、兜底,对标初级 FDE 岗位要求。

## 当前状态
- [x] D1: API 跑通(DeepSeek,OpenAI 兼容格式)
- [x] D2: 数据集就绪——51万文档解压完毕,题库引用 722 文档零缺失
- [ ] D3: 单文档问答 demo
- [ ] W2: 完整 RAG 链路(切分/向量检索/重排/引用)
- [ ] W3: 评测集跑分与迭代(先做 4 来源子集:44466 文档,保住 263/500 题)
- [ ] W4: Streamlit 上线 + 架构文档

## 数据规模
- 语料:511,962 份 txt(slack 285k / gmail 121k / linear 35k / gdrive 25k / hubspot 15k / fireflies 10k / github 8k / jira 6k / confluence 5k)
- 题库:500 题,10 类题型;引用文档 722 个,零缺失
- 子集决策:起步用 confluence+google_drive+jira+github(44466 份文档,覆盖 263 题);全量 51 万份做不动,后续视情况扩展

## 运行
```bash
python3 run.py
```

## 结构
```
run.py      # 脚本(每周迭代)
data/       # 数据集(见 .gitignore,不入库)
```
