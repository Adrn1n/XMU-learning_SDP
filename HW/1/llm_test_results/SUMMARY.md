# 103 课程作业：大模型应用开发
**测试时间**: 2026-09-13 09:09:49
**输出目录**: /workspace/1/llm_test_results

## 测试项目

1. API Key 配置状态检查 → `api_key_status.txt`
2. OpenAI 兼容模式连接测试 → `openai_compatible.txt`
3. 千问原生模式连接测试 → `qwen_native.txt`
4. LangChain init_chat_model 通用连接测试 → `init_chat_model.txt`
5. 文本嵌入模型测试 → `embedding.txt`
6. 文本重排序模型测试 → `rerank.txt`
7. LangChain PromptTemplate 测试 → `prompt_template.txt`
8. LangChain SystemMessage/HumanMessage 测试 → `system_human.txt`
9. LangChain 结构化输出测试 → `structured_output.txt`

## ⚠️ API Key 配置说明

脚本使用占位 API Key，实际调用需替换为真实Key：

```python
DASHSCOPE_API_KEY = "sk-placeholder-your-dashscope-key-here"
OPENAI_COMPAT_KEY = "sk-placeholder-your-openai-key-here"
```

**请将以上变量替换为你的真实百炼 API Key，然后重新运行脚本。**
